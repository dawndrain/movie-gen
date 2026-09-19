#!/usr/bin/env python3
"""Round-5 (duck_horses horror pass) prep. Idempotent; re-run = retry.

  frames : NBP stills for duck5_spec.NEW_FRAMES into frames/
  prep   : frames_sub downscales, vo5 text-match copies from earlier
           rounds, kept clips into outputs/duck5/, emit duck5.sh
"""
import shlex
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import duck5_spec as d5

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
FRAMES = HERE / "frames"
SUB = HERE / "frames_sub"
VO5 = HERE / "vo5"
CLIPS5 = HERE / "outputs" / "duck5"

# older specs and their VO dirs, newest first
OLD = [("round4_spec", "vo4"), ("slate_spec3", "vo3"),
       ("batch2_spec", "vo_b2"), ("pilots2_spec", "vo_p2"),
       ("slate_spec2", "vo2"), ("slate_spec", "vo"), ("spec", "vo")]
CLIP_DIRS = ["round4", "batch2", "slate2", "slate1", "video1"]


def gen_img(out: Path, aspect: str, prompt: str, refs):
    if out.exists():
        return f"skip {out.stem}"
    cmd = [sys.executable, str(GEN), "image", prompt,
           "--resolution", "2k", "--aspect_ratio", aspect]
    for r in refs:
        cmd += ["--image", str(HERE / r)]
    for attempt in (1, 2, 3):
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and res.stdout.strip():
            src = Path(res.stdout.strip().splitlines()[-1])
            shutil.copy(src, out)
            return f"OK   {out.stem}"
        err = (res.stdout + res.stderr).strip()[-300:]
        print(f"retry {out.stem} ({attempt}): {err}", flush=True)
    return f"FAIL {out.stem}"


def frames_phase():
    with ThreadPoolExecutor(max_workers=4) as pool:
        for r in pool.map(
                lambda j: gen_img(FRAMES / f"{j[0]}.png", j[1], j[2], j[3]),
                d5.NEW_FRAMES):
            print(r, flush=True)


def prep_phase():
    VO5.mkdir(exist_ok=True)
    CLIPS5.mkdir(parents=True, exist_ok=True)

    # vo5: text-match against earlier rounds; only changed lines need TTS
    idx = {}
    for mod, vod in OLD:
        m = __import__(mod)
        for shot, lines in m.LINES.items():
            for i, (spk, txt) in enumerate(lines):
                p = HERE / vod / f"{shot}_{i}_{spk}.mp3"
                if p.exists():
                    idx.setdefault((spk, txt), p)
    n_copy = n_need = 0
    for shot, lines in d5.LINES.items():
        for i, (spk, txt) in enumerate(lines):
            out = VO5 / f"{shot}_{i}_{spk}.mp3"
            if out.exists():
                continue
            src = idx.get((spk, txt))
            if src:
                shutil.copy(src, out)
                n_copy += 1
            else:
                n_need += 1
                print(f"TTS needed: {shot} [{spk}] {txt[:50]}...")
    print(f"vo5: {n_copy} copied, {n_need} to synthesize")

    # kept clips
    new_names = {c[0] for c in d5.CLIPS}
    wanted = [s for ep in d5.EPISODES.values() for s in ep
              if s not in d5.STILLS and s not in new_names]
    for shot in wanted:
        out = CLIPS5 / f"{shot}.mp4"
        if out.exists():
            continue
        for d in CLIP_DIRS:
            src = HERE / "outputs" / d / f"{shot}.mp4"
            if src.exists():
                shutil.copy(src, out)
                print(f"clip {shot}  <- {d}")
                break
        else:
            print(f"MISSING CLIP: {shot}")

    # frames_sub for the new clips
    for name in new_names:
        f2k, subp = FRAMES / f"{name}.png", SUB / f"{name}.png"
        if f2k.exists() and not subp.exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(f2k),
                            "-vf", "scale=1280:-2", str(subp)], check=True)
            print(f"sub  {name}")

    # emit the batch script from the same shot table
    lines = ["#!/bin/bash", "# round 5: duck_horses horror pass 2026-08-29"]
    for name, dur, prompt, genre in d5.CLIPS:
        lines.append(
            f"gen {name} {dur} {shlex.quote(prompt)} "
            f"--start-image frames_sub/{name}.png --aspect_ratio 16:9 "
            f"--genre {genre}")
    (HERE / "duck5.sh").write_text("\n".join(lines) + "\n")
    print(f"duck5.sh: {len(d5.CLIPS)} shots")


if __name__ == "__main__":
    phase = sys.argv[1] if len(sys.argv) > 1 else "frames"
    {"frames": frames_phase, "prep": prep_phase}[phase]()
