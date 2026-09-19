#!/usr/bin/env python3
"""1440p MASTER assembly (the playbook's resolution trick — no AI upscale).
Same shot table and mix graph as make_film.py, but: 2560x1440 lanczos
upscale + light unsharp on clip segments, title cards rebuilt natively
sharp from the 2k PNGs, CRF 16 + fat maxrate. Build ONCE, after director
sign-off (film_v4 approved 2026-08-09).

Usage: python3 make_master.py [label]    -> outputs/film_<label>.mp4
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec

HERE = Path(__file__).parent
VO = HERE / "vo"
CLIPS = HERE / "outputs" / "video1"
SEG = HERE / "outputs" / "film_segs_1440"
FRAMES = HERE / "frames"
MUS = HERE / "music"
AMB = HERE / "ambience"

W, H, FPS = 2560, 1440, 24
HEAD, GAP, TAIL = 0.5, 0.5, 0.9
DEFAULT_HOLD = 4.0
DUCK = "sidechaincompress=threshold=0.02:ratio=8:attack=80:release=900"


def dur_of(p: Path) -> float:
    return float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip())


def build_segment(idx: int, shot: str) -> tuple[Path, float]:
    lines = spec.LINES[shot]
    mp3s = [VO / f"{shot}_{i}_{sp}.mp3" for i, (sp, _) in enumerate(lines)]
    durs = [dur_of(m) for m in mp3s]
    total = (HEAD + sum(durs) + GAP * max(0, len(durs) - 1) + TAIL) if durs \
        else spec.SILENT_HOLD.get(shot, DEFAULT_HOLD)
    mp4 = SEG / f"{idx:02d}_{shot}.mp4"
    if mp4.exists():
        return mp4, dur_of(mp4)

    clip = CLIPS / f"{shot}.mp4"
    if clip.exists():
        cdur = dur_of(clip)
        pad = max(0.0, total - cdur)
        vin = ["-i", str(clip)]
        # 480p -> 1440p: lanczos + a light unsharp (resolution trick)
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
              f"crop={W}:{H},setsar=1,fps={FPS},unsharp=5:5:0.4:5:5:0.0")
        if pad > 0.01:
            vf += f",tpad=stop_mode=clone:stop_duration={pad + 0.2:.3f}"
    else:  # title cards: 2k PNGs are natively sharp at 1440p — no unsharp
        vin = ["-loop", "1", "-t", f"{total:.3f}",
               "-i", str(FRAMES / f"{shot}.png")]
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
              f"crop={W}:{H},setsar=1,fps={FPS}")

    cmd = ["ffmpeg", "-y", "-v", "error", *vin]
    for m in mp3s:
        cmd += ["-i", str(m)]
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
    af += f"{parts}concat=n={len(mp3s) * 2 + 1}:v=0:a=1[a]"
    if not mp3s:
        af = f"aevalsrc=0|0:s=48000:d={total:.3f}[a]"
    cmd += ["-filter_complex", f"[0:v]{vf},format=yuv420p[v];{af}",
            "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
            "-maxrate", "40M", "-bufsize", "80M",
            "-c:a", "aac", "-ar", "48000", "-b:a", "160k", str(mp4)]
    subprocess.run(cmd, check=True)
    return mp4, total


def spans_from_marks(marks, offsets, total, end_words):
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
    return float(re.findall(r"I:\s*(-?[\d.]+)\s*LUFS", res.stderr)[-1])


def main(label: str):
    SEG.mkdir(parents=True, exist_ok=True)
    missing = [s for s in spec.ORDER if s in spec.CLIPS
               and not (CLIPS / f"{s}.mp4").exists()]
    if missing:
        raise SystemExit(f"missing clips: {missing}")
    segs, offsets, t = [], {}, 0.0
    for idx, shot in enumerate(spec.ORDER):
        mp4, d = build_segment(idx, shot)
        segs.append((shot, mp4, d))
        offsets[shot] = t
        t += d
        print(f"seg {shot}: {d:.1f}s", flush=True)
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
          f"ambience {amb_gain:+.1f} dB")

    mspans = spans_from_marks(spec.MUSIC_MARKS, offsets, total, {"silence"})
    aspans = spans_from_marks(spec.AMB_MARKS, offsets, total, {"none"})
    mspans = [(c, s, e) for c, s, e in mspans if (MUS / f"mus_{c}.m4a").exists()]
    aspans = [(b, s, e) for b, s, e in aspans if (AMB / f"{b}_loop.m4a").exists()]

    inputs = ["-i", str(base)]
    fc, labels = [], []
    for k, (name, s, e) in enumerate(mspans + aspans):
        gain = mus_gain if k < len(mspans) else amb_gain
        f = (MUS / f"mus_{name}.m4a") if k < len(mspans) else (AMB / f"{name}_loop.m4a")
        inputs += ["-stream_loop", "-1", "-i", str(f)]
        d = e - s
        fc.append(f"[{k + 1}:a]aresample=48000,atrim=duration={d:.3f},"
                  f"afade=t=in:d=1.5,afade=t=out:st={max(0, d - 3):.3f}:d=3,"
                  f"volume={gain:.1f}dB,adelay={int(s * 1000)}|{int(s * 1000)},"
                  f"apad,atrim=duration={total:.3f}[s{k}]")
        labels.append(f"[s{k}]")
    fc.append("".join(labels)
              + f"amix=inputs={len(labels)}:normalize=0:duration=longest[beds]")
    fc.append(f"[beds][0:a]{DUCK}[bedsd]")
    fc.append(f"[0:a][bedsd]amix=inputs=2:normalize=0:duration=first,"
              f"afade=t=out:st={total - 3:.2f}:d=3[am]")
    graph = SEG / "mix_graph.txt"
    graph.write_text(";".join(fc))
    out = HERE / "outputs" / f"film_{label}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs,
                    "-filter_complex_script", str(graph),
                    "-map", "0:v", "-map", "[am]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    str(out)], check=True)
    print(f"wrote {out} — {total / 60:.1f} min, {len(segs)} shots")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "master1440")
