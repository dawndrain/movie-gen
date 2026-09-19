#!/usr/bin/env python3
"""One-shot fix loop. Never rm's a take, never blocks assembly on a human.

    python3 fix.py <shot>                  # roll 1, auto-pick, reassemble
    python3 fix.py <shot> --takes 3        # roll 3 candidates in parallel
    python3 fix.py <shot> --review         # roll, QC, build candidates.html,
                                           #   install nothing (interactive)
    python3 fix.py <shot> --install c2     # install a candidate from --review
    python3 fix.py <shot> --no-assemble    # install best but skip film rebuild

Flow: archive current take -> outputs/rejects/<shot>_takeK.mp4; emit the
shot's current spec prompt; roll N candidates -> outputs/candidates/;
QC each (qc_hook cascade); auto-pick best (dialogue: word-match, then
fewest flags; mute: fewest flags, then most motion); install; rebuild the
film segment and kick a full reassembly in the BACKGROUND with the next
free film_vN label. --review is the interactive exception.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import spec
import qc_hook

V1 = HERE / "outputs" / "video1"
REJ = HERE / "outputs" / "rejects"
CAND = HERE / "outputs" / "candidates"
SEGS = HERE / "outputs" / "film_segs"


def archive(shot):
    cur = V1 / f"{shot}.mp4"
    if not cur.exists():
        return
    REJ.mkdir(parents=True, exist_ok=True)
    k = 1
    while (REJ / f"{shot}_take{k}.mp4").exists():
        k += 1
    shutil.move(str(cur), REJ / f"{shot}_take{k}.mp4")
    print(f"archived current take -> rejects/{shot}_take{k}.mp4")


def emit_line(shot):
    """Get the shot's gen line from make_clips (restores videos_v1.sh)."""
    subprocess.run([sys.executable, "make_clips.py", shot],
                   cwd=HERE, check=True, capture_output=True)
    line = next(l for l in (HERE / "videos_v1.sh").read_text().splitlines()
                if l.startswith(f"gen {shot} "))
    subprocess.run([sys.executable, "make_clips.py"],
                   cwd=HERE, check=True, capture_output=True)
    return line


def roll(shot, n):
    CAND.mkdir(parents=True, exist_ok=True)
    line = emit_line(shot)
    lines = ["#!/bin/bash"]
    for i in range(1, n + 1):
        lines.append(line.replace(f"gen {shot} ", f"gen {shot}__c{i} ", 1))
    sh = HERE / "_fix_batch.sh"
    sh.write_text("\n".join(lines) + "\n")
    subprocess.run([sys.executable, str(HERE.parent / "tools" / "pool_run.py"),
                    "_fix_batch.sh", "outputs/candidates", str(n), "fast"],
                   cwd=HERE, check=True)
    out = [CAND / f"{shot}__c{i}.mp4" for i in range(1, n + 1)]
    return [p for p in out if p.exists()]


def qc(shot, clips):
    res = []
    for p in clips:
        r = {"shot": shot, "clip": str(p)}
        r["motion"], r["spike"], r["spike_t"] = qc_hook.motion_and_spike(p)
        ov = set(spec.OVERLAY.get(shot, []))
        performed = [t for i, (sp, t) in enumerate(spec.LINES.get(shot, []))
                     if i not in ov]
        if performed:
            want = " ".join(performed)
            heard = qc_hook.transcribe(p, "base")
            m = qc_hook.word_match(heard, want)
            if m < qc_hook.MATCH_OK:
                h2 = qc_hook.transcribe(p, "small")
                m2 = qc_hook.word_match(h2, want)
                if m2 > m:
                    heard, m = h2, m2
            r["heard"], r["match"] = heard, round(m, 3)
        flags = []
        if performed and r["match"] < qc_hook.MATCH_OK:
            flags.append("check-dialogue")
        if r["spike"] > 6:
            flags.append("check-cut")
        if 0 <= r["motion"] < 1.0:
            flags.append("check-motion")
        r["flags"] = flags
        res.append(r)
        print(f"  {p.name}: motion {r['motion']:.2f} spike {r['spike']:.1f}x"
              + (f" match {r['match']:.0%}" if performed else "")
              + (f"  [{' '.join(flags)}]" if flags else "  [clean]"))
    return res


def pick(results):
    def key(r):
        return (-(r.get("match", 1.0)), len(r["flags"]), -r["motion"])
    return sorted(results, key=key)[0]


def install(shot, cand_path, assemble=True):
    shutil.copy(str(cand_path), V1 / f"{shot}.mp4")
    idx = spec.ORDER.index(shot)
    seg = SEGS / f"{idx:02d}_{shot}.mp4"
    if seg.exists():
        seg.unlink()
    print(f"installed {Path(cand_path).name} -> video1/{shot}.mp4")
    if not assemble:
        return
    k = 1
    while (HERE / "outputs" / f"film_v{k}.mp4").exists():
        k += 1
    log = open(HERE / "outputs" / f"_assemble_v{k}.log", "w")
    subprocess.Popen([sys.executable, "make_film.py", f"v{k}"],
                     cwd=HERE, stdout=log, stderr=log)
    print(f"reassembling film_v{k}.mp4 in the background "
          f"(log: outputs/_assemble_v{k}.log)")


def review_page(shot, results):
    rows = []
    for r in results:
        name = Path(r["clip"]).name
        rows.append(
            f'<h3>{name} — motion {r["motion"]:.2f}, spike {r["spike"]:.1f}x'
            + (f', match {r["match"]:.0%}' if "match" in r else "")
            + (f' — {" ".join(r["flags"])}' if r["flags"] else " — clean")
            + f'</h3><video controls preload="metadata" width="640" '
              f'src="outputs/candidates/{name}"></video>'
            + (f'<p>heard: {r.get("heard","")}</p>' if "heard" in r else ""))
    (HERE / "candidates.html").write_text(
        '<!doctype html><meta charset="utf-8"><style>body{background:#141417;'
        'color:#e8e8ea;font:15px/1.5 -apple-system,sans-serif;max-width:900px;'
        'margin:24px auto}h3{color:#fc6}</style>'
        f'<h1>{shot} — candidates</h1>'
        f'<p>Install one with: <code>python3 fix.py {shot} --install cN'
        '</code></p>' + "".join(rows))
    print(f"wrote candidates.html — pick with: "
          f"python3 fix.py {shot} --install cN")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("shot")
    ap.add_argument("--takes", type=int, default=1)
    ap.add_argument("--review", action="store_true")
    ap.add_argument("--install", metavar="cN")
    ap.add_argument("--no-assemble", action="store_true")
    a = ap.parse_args()
    assert a.shot in spec.ORDER, f"unknown shot {a.shot}"

    if a.install:
        cand = CAND / f"{a.shot}__{a.install}.mp4"
        assert cand.exists(), cand
        archive(a.shot)
        install(a.shot, cand, assemble=not a.no_assemble)
        sys.exit(0)

    cands = roll(a.shot, a.takes)
    assert cands, "all candidate rolls failed"
    results = qc(a.shot, cands)
    if a.review:
        review_page(a.shot, results)
    else:
        best = pick(results)
        archive(a.shot)
        install(a.shot, Path(best["clip"]), assemble=not a.no_assemble)
