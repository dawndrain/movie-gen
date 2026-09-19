#!/usr/bin/env python3
# Adapted from tools/templates/make_animatic.py. Skylight addition: the
# color-grade roadmap (spec.PHASES / PHASE_OF) is applied per shot as an
# ffmpeg eq+colorbalance chain, so the drift is continuous and exact —
# and c03_replay is literally b10_plaza's frame under the phase-D grade
# (FRAME_ALIAS). NO_FRAME shots (POV black, title) are synthesized.
"""Usage: python3 make_animatic.py tts          # vo/ mp3s (skips existing)
       python3 make_animatic.py build        # per-shot segments + concat
       python3 make_animatic.py mix [label]  # -> outputs/animatic_<label>.mp4
       python3 make_animatic.py all [label]
"""
import json
import re
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec

HERE = Path(__file__).parent
VO = HERE / "vo"
SEG = HERE / "outputs" / "animatic_segs"
FRAMES = HERE / "frames"
MUS = HERE / "music"
AMB = HERE / "ambience"
SFX = HERE / "sfx"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

W, H, FPS, SS = 1280, 720, 24, 2
HEAD, GAP, TAIL = 0.5, 0.5, 0.9
DEFAULT_HOLD = 4.0
FONT = "/System/Library/Fonts/Helvetica.ttc"

DUCK = "sidechaincompress=threshold=0.02:ratio=8:attack=80:release=900"

# hard-sync sound effects: shot -> [(sfx_name, offset_s, gain_db)]
SFX_MARKS = {
    "a05_drawer": [("eeeonk", 1.0, 0.0), ("eeeonk", 3.2, 0.0)],
    "a12_perimeter": [("heartbeat", 0.3, 4.0)],
    "b13c_song": [("sing_crystal", 0.8, 2.0)],
    "f01_drawer2": [("eeeonk", 1.0, 0.0)],
    "e05_settled": [("chime", 0.4, 0.0)],
    "f05_title": [("eeeonk", 2.8, -6.0)],
}
SFX_WAV = {"chime", "heartbeat"}


def dur_of(p: Path) -> float:
    return float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip())


# ------------------------------------------------------------------ tts ----

def tts_one(shot: str, i: int, speaker: str, text: str) -> str:
    out = VO / f"{shot}_{i}_{speaker}.mp3"
    if out.exists():
        return f"skip {out.name}"
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{spec.CAST[speaker]}",
        data=json.dumps({"text": text, "model_id": "eleven_multilingual_v2"}).encode(),
        headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    err = ""
    for attempt in (1, 2, 3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                out.write_bytes(r.read())
            return f"OK   {out.name}"
        except Exception as e:
            err = str(e)
    return f"FAIL {out.name}: {err}"


def tts_phase():
    VO.mkdir(exist_ok=True)
    jobs = [(s, i, sp, tx) for s in spec.ORDER
            for i, (sp, tx) in enumerate(spec.LINES[s])]
    print(f"{len(jobs)} lines, {sum(len(t) for *_, t in jobs)} chars")
    with ThreadPoolExecutor(max_workers=4) as pool:
        for r in pool.map(lambda j: tts_one(*j), jobs):
            print(r, flush=True)


# ------------------------------------------------------- frames & grade ----

def frame_path(shot: str) -> Path:
    if shot in spec.NO_FRAME:
        return synth_frame(shot)
    return FRAMES / f"{spec.FRAME_ALIAS.get(shot, shot)}.png"


def synth_frame(shot: str) -> Path:
    out = FRAMES / f"_{shot}.png"
    if out.exists():
        return out
    vf = "color=black:size=1280x720"
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", vf,
           "-frames:v", "1"]
    if shot == "f05_title":
        cmd += ["-vf",
                f"drawtext=fontfile={FONT}:text='SKYLIGHT':x=(w-tw)/2:"
                f"y=(h-th)/2:fontsize=64:fontcolor=white@0.92"]
    cmd += [str(out)]
    subprocess.run(cmd, check=True)
    return out


def grade_vf(shot: str) -> str:
    ph = spec.PHASES[spec.PHASE_OF[shot]]
    if ph == spec.PHASES["FULL"]:
        return ""
    g = (f"eq=saturation={ph['sat']}:contrast={ph['con']}:"
         f"brightness={ph['bri']}:gamma={ph['gam']}")
    w = ph["warm"]
    if abs(w) > 1e-6:
        g += f",colorbalance=rm={w:.3f}:bm={-w:.3f}"
    return g


# ------------------------------------------------------- segments (build) ----

def kenburns_vf(idx: int, shot: str, dur: float) -> str:
    n = max(int(round(dur * FPS)), 2)
    if shot in spec.KB_LOCK:
        return (f"scale={W}:{H}:force_original_aspect_ratio=increase,"
                f"crop={W}:{H},setsar=1,fps={FPS}")
    move = "in" if idx % 2 == 0 else "out"
    amt = 0.045
    z = (f"(1+{amt}*on/{n - 1})" if move == "in"
         else f"({1 + amt}-{amt}*on/{n - 1})")
    ww, hh = W * SS, H * SS
    l, r = f"({ww}-{ww}/{z})/2", f"({ww}+{ww}/{z})/2"
    t, b = f"({hh}-{hh}/{z})/2", f"({hh}+{hh}/{z})/2"
    return (f"scale={ww}:{hh}:force_original_aspect_ratio=increase,"
            f"crop={ww}:{hh},fps={FPS},"
            f"perspective=eval=frame:interpolation=cubic:"
            f"x0='{l}':y0='{t}':x1='{r}':y1='{t}':"
            f"x2='{l}':y2='{b}':x3='{r}':y3='{b}',"
            f"scale={W}:{H},setsar=1")


def build_segment(idx: int, shot: str) -> tuple[Path, float]:
    lines = spec.LINES[shot]
    mp3s = [VO / f"{shot}_{i}_{sp}.mp3" for i, (sp, _) in enumerate(lines)]
    durs = [dur_of(m) for m in mp3s]
    total = (HEAD + sum(durs) + GAP * max(0, len(durs) - 1) + TAIL) if durs \
        else spec.SILENT_HOLD.get(shot, DEFAULT_HOLD)
    mp4 = SEG / f"{idx:02d}_{shot}.mp4"
    if mp4.exists():
        return mp4, dur_of(mp4)

    vf = kenburns_vf(idx, shot, total)
    g = grade_vf(shot)
    if g:
        vf += "," + g
    if Path(FONT).exists():
        label = f"{shot} [{spec.PHASE_OF[shot]}]"
        vf += (f",drawtext=fontfile={FONT}:text='{label}':x=10:y=10:fontsize=16:"
               f"fontcolor=white@0.55:box=1:boxcolor=black@0.3:boxborderw=4")
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-loop", "1", "-t", f"{total:.3f}", "-i", str(frame_path(shot))]
    for m in mp3s:
        cmd += ["-i", str(m)]
    n_in = 1 + len(mp3s)
    sfx = [(SFX / f"{n}.{'wav' if n in SFX_WAV else 'mp3'}", off, gdb)
           for n, off, gdb in SFX_MARKS.get(shot, [])]
    sfx = [(p, off, gdb) for p, off, gdb in sfx if p.exists()]
    for p, _, _ in sfx:
        cmd += ["-i", str(p)]
    af = f"aevalsrc=0|0:s=48000:d={HEAD}[l];"
    parts = "[l]"
    for i in range(len(mp3s)):
        af += f"[{i + 1}:a]aformat=sample_rates=48000:channel_layouts=stereo[a{i}];"
        parts += f"[a{i}]"
        if i < len(mp3s) - 1:
            af += f"aevalsrc=0|0:s=48000:d={GAP}[g{i}];"
            parts += f"[g{i}]"
    af += f"aevalsrc=0|0:s=48000:d={TAIL}[t];"
    parts += "[t]"
    af += f"{parts}concat=n={len(mp3s) * 2 + 1}:v=0:a=1[dlg]"
    if not mp3s:
        af = f"aevalsrc=0|0:s=48000:d={total:.3f}[dlg]"
    if sfx:
        labs = ["[dlg]"]
        for k, (p, off, gdb) in enumerate(sfx):
            af += (f";[{n_in + k}:a]aformat=sample_rates=48000:"
                   f"channel_layouts=stereo,volume={gdb:.1f}dB,"
                   f"adelay={int(off * 1000)}|{int(off * 1000)}[fx{k}]")
            labs.append(f"[fx{k}]")
        af += (f";{''.join(labs)}amix=inputs={len(labs)}:normalize=0:"
               f"duration=first[a]")
    else:
        af += ";[dlg]anull[a]"
    cmd += ["-filter_complex", f"[0:v]{vf},format=yuv420p[v];{af}",
            "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
            "-c:a", "aac", "-ar", "48000", "-b:a", "160k", str(mp4)]
    subprocess.run(cmd, check=True)
    return mp4, total


def build_phase() -> list[tuple[str, Path, float]]:
    SEG.mkdir(parents=True, exist_ok=True)
    missing = [s for s in spec.ORDER
               if s not in spec.NO_FRAME and not frame_path(s).exists()]
    if missing:
        raise SystemExit(f"missing frames: {missing}")
    out = []
    for idx, shot in enumerate(spec.ORDER):
        mp4, d = build_segment(idx, shot)
        out.append((shot, mp4, d))
        print(f"seg {shot}: {d:.1f}s", flush=True)
    return out


# ----------------------------------------------------------------- mix ----

def spans_from_marks(marks: dict, offsets: dict, total: float,
                     end_words: set) -> list[tuple[str, float, float]]:
    spans, cur = [], None
    for shot in spec.ORDER:
        if shot in marks:
            if cur:
                spans.append((cur[0], cur[1], offsets[shot]))
                cur = None
            if marks[shot] not in end_words:
                cur = (marks[shot], offsets[shot])
    if cur:
        spans.append((cur[0], cur[1], total))
    return spans


def speech_anchor() -> float:
    listing = HERE / "outputs" / "_speech_concat.txt"
    mp3s = sorted(VO.glob("*.mp3"))
    listing.write_text("".join(f"file '{p.resolve()}'\n" for p in mp3s))
    res = subprocess.run(
        ["ffmpeg", "-f", "concat", "-safe", "0", "-i", str(listing),
         "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"I:\s*(-?[\d.]+)\s*LUFS", res.stderr)
    return float(m[-1])


def mix_phase(label: str):
    segs = build_phase()
    offsets, t = {}, 0.0
    for shot, _, d in segs:
        offsets[shot] = t
        t += d
    total = t

    concat_list = SEG / "concat.txt"
    concat_list.write_text("".join(f"file '{p.resolve()}'\n" for _, p, _ in segs))
    base = SEG / "_base.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                    "-i", str(concat_list), "-c", "copy", str(base)], check=True)

    anchor = speech_anchor()
    mus_gain = (anchor + spec.MUSIC_DB) - (-30.0)
    amb_gain = (anchor + spec.AMB_DB) - (-30.0)
    print(f"speech anchor {anchor:.1f} LUFS -> music {mus_gain:+.1f} dB, "
          f"ambience {amb_gain:+.1f} dB, + sidechain duck under dialogue")

    mspans = spans_from_marks(spec.MUSIC_MARKS, offsets, total, {"silence"})
    aspans = spans_from_marks(spec.AMB_MARKS, offsets, total, {"none"})
    mspans = [(c, s, e) for c, s, e in mspans if (MUS / f"mus_{c}.m4a").exists()]
    aspans = [(b, s, e) for b, s, e in aspans if (AMB / f"{b}_loop.m4a").exists()]
    print(f"{len(mspans)} music spans, {len(aspans)} ambience spans")

    boost_at = {round(offsets[sh], 3): b for sh, b in
                getattr(spec, "MUSIC_BOOST_AT", {}).items() if sh in offsets}
    inputs = ["-i", str(base)]
    fc, labels = [], []
    for k, (name, s, e) in enumerate(mspans + aspans):
        gain = mus_gain if k < len(mspans) else amb_gain
        if k < len(mspans):
            gain += getattr(spec, "MUSIC_BOOST", {}).get(name, 0.0)
            gain += boost_at.get(round(s, 3), 0.0)
        f = (MUS / f"mus_{name}.m4a") if k < len(mspans) else (AMB / f"{name}_loop.m4a")
        idx = k + 1
        inputs += ["-stream_loop", "-1", "-i", str(f)]
        d = e - s
        # a span that runs to end-of-film skips its own fade-out (the
        # master fade handles it; double fades die early — playbook)
        fade_out = ("" if e >= total - 0.5
                    else f"afade=t=out:st={max(0, d - 3):.3f}:d=3,")
        fc.append(f"[{idx}:a]aresample=48000,atrim=duration={d:.3f},"
                  f"afade=t=in:d=1.5,{fade_out}"
                  f"volume={gain:.1f}dB,adelay={int(s * 1000)}|{int(s * 1000)},"
                  f"apad,atrim=duration={total:.3f}[s{k}]")
        labels.append(f"[s{k}]")
    if labels:
        fc.append("".join(labels)
                  + f"amix=inputs={len(labels)}:normalize=0:duration=longest[beds]")
        fc.append(f"[beds][0:a]{DUCK}[bedsd]")
        fc.append(f"[0:a][bedsd]amix=inputs=2:normalize=0:duration=first,"
                  f"afade=t=out:st={total - 3:.2f}:d=3[am]")
    else:
        fc.append(f"[0:a]afade=t=out:st={total - 3:.2f}:d=3[am]")
    graph = SEG / "mix_graph.txt"
    graph.write_text(";".join(fc))
    out = HERE / "outputs" / f"animatic_{label}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs,
                    "-filter_complex_script", str(graph),
                    "-map", "0:v", "-map", "[am]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    str(out)], check=True)
    print(f"wrote {out} — {total / 60:.1f} min, {len(segs)} shots")


if __name__ == "__main__":
    phase = sys.argv[1] if len(sys.argv) > 1 else "all"
    label = sys.argv[2] if len(sys.argv) > 2 else "v1"
    if phase in ("tts", "all"):
        tts_phase()
    if phase == "build":
        build_phase()
    if phase in ("mix", "all"):
        mix_phase(label)
