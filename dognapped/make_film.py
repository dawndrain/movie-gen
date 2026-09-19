#!/usr/bin/env python3
"""Assemble the DOGNAPPED film: Seedance clips + the animatic's mix graph.

Segment rules (per shot):
- STILLS (title/end cards): still frames, locked, silent.
- Speech shots: the clip's own performed dialogue audio, loudnormed to
  ~2dB over the TTS anchor (padded-clip dilution law, 2026-07-28).
  Segment duration = clip duration, extended if scripted overlays run
  longer (tail freeze via tpad — never stretch a speech clip).
- OVERLAY lines (phone voice / letter voice / off-screen VO) are TTS
  mp3s laid at scripted offsets (HEAD + preceding line durs + GAPs);
  spec.PHONE shots get a tinny phone EQ.
- Mute/silent shots: clip video fitted to the animatic hold (trim long;
  setpts-stretch short up to 1.35x — mute ambient motion only; tpad
  beyond), clip audio dropped.
- Missing clip -> animatic-style still fallback so partial assemblies work.

Music/ambience: same spans, LUFS placement and sidechain duck as
make_animatic.py, offsets recomputed from film segment durations.

Usage: python3 make_film.py [label]   -> outputs/film_<label>.mp4 (480p preview)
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
SEG = HERE / "outputs" / "film_segs"
FRAMES = HERE / "frames"
MUS = HERE / "music"
AMB = HERE / "ambience"

W, H, FPS = 854, 480, 24
HEAD, GAP, TAIL = 0.5, 0.5, 0.9
DEFAULT_HOLD = 4.0
MAX_STRETCH = 1.35
SPEECH_TARGET = -17.7          # ~2dB over the -19.7 TTS anchor
DUCK = "sidechaincompress=threshold=0.02:ratio=8:attack=80:release=900"
PHONE_EQ = "highpass=f=380,lowpass=f=3150,acompressor=threshold=0.1:ratio=4"


def dur_of(p: Path) -> float:
    return float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(p)], capture_output=True,
        text=True).stdout.strip())


def line_offsets(shot):
    """Scripted start offset of each line (animatic arithmetic)."""
    durs = [dur_of(VO / f"{shot}_{i}_{sp}.mp3")
            for i, (sp, _) in enumerate(spec.LINES[shot])]
    offs, t = [], HEAD
    for d in durs:
        offs.append(t)
        t += d + GAP
    total = (t - GAP + TAIL) if durs else 0.0
    return offs, durs, total


def scripted_total(shot):
    lines = spec.LINES[shot]
    if not lines:
        return spec.SILENT_HOLD.get(shot, DEFAULT_HOLD)
    _, durs, total = line_offsets(shot)
    return total


def vf_fit(stretch=1.0):
    s = f"setpts={stretch:.4f}*PTS," if abs(stretch - 1) > 0.001 else ""
    return (f"{s}scale={W}:{H}:force_original_aspect_ratio=increase,"
            f"crop={W}:{H},setsar=1,fps={FPS}")


def build_segment(idx: int, shot: str) -> tuple[Path, float]:
    mp4 = SEG / f"{idx:02d}_{shot}.mp4"
    if mp4.exists() and mp4.stat().st_size > 0:
        return mp4, dur_of(mp4)
    if mp4.exists():
        mp4.unlink()          # 0-byte cache trap (goddess 2026-07-31)

    lines = spec.LINES[shot]
    ov = set(spec.OVERLAY.get(shot, []))
    performed = [i for i in range(len(lines)) if i not in ov]
    clip = CLIPS / f"{shot}.mp4"
    offs, durs, total_scripted = (line_offsets(shot) if lines
                                  else ([], [], 0.0))
    if not lines:
        total_scripted = spec.SILENT_HOLD.get(shot, DEFAULT_HOLD)

    use_clip = clip.exists() and shot not in spec.STILLS
    speech = bool(performed) and use_clip

    if speech:
        cdur = dur_of(clip)
        total = max(cdur, total_scripted)
    else:
        total = total_scripted

    # ---- video chain
    if use_clip:
        cdur = dur_of(clip)
        if speech:
            stretch, pad = 1.0, max(0.0, total - cdur)
        elif cdur >= total:
            stretch, pad = 1.0, 0.0
        elif total / cdur <= MAX_STRETCH:
            stretch, pad = total / cdur, 0.0
        else:
            stretch, pad = MAX_STRETCH, total - cdur * MAX_STRETCH
        vf = vf_fit(stretch)
        if pad > 0.005:
            vf += f",tpad=stop_mode=clone:stop_duration={pad:.3f}"
        if speech and pad > 1.0:
            # long frozen tail (overlay lines outlast the 15s clip cap):
            # hide it under a slow whole-segment push-in so the hold
            # reads as an intentional beat, not a stuck frame
            n = max(int(round(total * FPS)), 2)
            amt = 0.05
            z = f"(1+{amt}*on/{n - 1})"
            ww, hh = W * 2, H * 2
            l, r = f"({ww}-{ww}/{z})/2", f"({ww}+{ww}/{z})/2"
            tt, bb = f"({hh}-{hh}/{z})/2", f"({hh}+{hh}/{z})/2"
            vf += (f",scale={ww}:{hh},perspective=eval=frame:"
                   f"interpolation=cubic:"
                   f"x0='{l}':y0='{tt}':x1='{r}':y1='{tt}':"
                   f"x2='{l}':y2='{bb}':x3='{r}':y3='{bb}',"
                   f"scale={W}:{H},setsar=1")
        v_in = ["-i", str(clip)]
    else:
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,"
              f"crop={W}:{H},setsar=1,fps={FPS}")
        v_in = ["-loop", "1", "-t", f"{total:.3f}",
                "-i", str(FRAMES / f"{shot}.png")]

    # ---- audio chain
    cmd = ["ffmpeg", "-y", "-v", "error"] + v_in
    fc, amix = [], []
    if speech:
        fc.append(f"[0:a]loudnorm=I={SPEECH_TARGET}:TP=-1.5:LRA=11,"
                  f"aresample=48000,apad,atrim=duration={total:.3f}[base]")
        amix.append("[base]")
    else:
        fc.append(f"aevalsrc=0|0:s=48000:d={total:.3f}[base]")
        amix.append("[base]")
    n_in = 1
    for i in sorted(ov | (set() if speech else set(range(len(lines))))):
        sp = lines[i][0]
        cmd += ["-i", str(VO / f"{shot}_{i}_{sp}.mp3")]
        eq = PHONE_EQ + "," if shot in spec.PHONE else ""
        fc.append(f"[{n_in}:a]{eq}aresample=48000,"
                  f"adelay={int(offs[i] * 1000)}|{int(offs[i] * 1000)},"
                  f"apad,atrim=duration={total:.3f}[o{i}]")
        amix.append(f"[o{i}]")
        n_in += 1
    if len(amix) > 1:
        fc.append("".join(amix) +
                  f"amix=inputs={len(amix)}:normalize=0:duration=first[a]")
    else:
        fc.append(f"{amix[0]}acopy[a]")
    fc.insert(0, f"[0:v]{vf},format=yuv420p[v]")
    cmd += ["-filter_complex", ";".join(fc),
            "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
            "-c:a", "aac", "-ar", "48000", "-b:a", "160k", str(mp4)]
    subprocess.run(cmd, check=True)
    return mp4, dur_of(mp4)


def speech_anchor() -> float:
    listing = HERE / "outputs" / "_speech_concat.txt"
    mp3s = sorted(VO.glob("*.mp3"))
    listing.write_text("".join(f"file '{p.resolve()}'\n" for p in mp3s))
    res = subprocess.run(
        ["ffmpeg", "-f", "concat", "-safe", "0", "-i", str(listing),
         "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s*(-?[\d.]+)\s*LUFS", res.stderr)[-1])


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


def main(label: str):
    SEG.mkdir(parents=True, exist_ok=True)
    segs, offsets, t = [], {}, 0.0
    missing = []
    for idx, shot in enumerate(spec.ORDER):
        if shot not in spec.STILLS and not (CLIPS / f"{shot}.mp4").exists():
            missing.append(shot)
        mp4, d = build_segment(idx, shot)
        offsets[shot] = t
        segs.append((shot, mp4, d))
        t += d
        print(f"seg {shot}: {d:.1f}s", flush=True)
    total = t
    if missing:
        print(f"NOTE: {len(missing)} shots fell back to stills: {missing}")

    concat_list = SEG / "concat.txt"
    concat_list.write_text("".join(f"file '{p.resolve()}'\n"
                                   for _, p, _ in segs))
    base = SEG / "_base.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe",
                    "0", "-i", str(concat_list), "-c", "copy", str(base)],
                   check=True)

    anchor = speech_anchor()
    mus_gain = (anchor + spec.MUSIC_DB) - (-30.0)
    amb_gain = (anchor + spec.AMB_DB) - (-30.0)
    print(f"speech anchor {anchor:.1f} LUFS -> music {mus_gain:+.1f} dB, "
          f"ambience {amb_gain:+.1f} dB, + duck")

    mspans = spans_from_marks(spec.MUSIC_MARKS, offsets, total, {"silence"})
    aspans = spans_from_marks(spec.AMB_MARKS, offsets, total, {"none"})
    mspans = [(c, s, e) for c, s, e in mspans
              if (MUS / f"mus_{c}.m4a").exists()]
    aspans = [(b, s, e) for b, s, e in aspans
              if (AMB / f"{b}_loop.m4a").exists()]
    print(f"{len(mspans)} music spans, {len(aspans)} ambience spans")

    inputs = ["-i", str(base)]
    fc, labels = [], []
    for k, (name, s, e) in enumerate(mspans + aspans):
        gain = mus_gain if k < len(mspans) else amb_gain
        f = (MUS / f"mus_{name}.m4a") if k < len(mspans) \
            else (AMB / f"{name}_loop.m4a")
        inputs += ["-stream_loop", "-1", "-i", str(f)]
        d = e - s
        skip_fade = (e >= total - 0.5)      # master fade handles the end
        fade_out = "" if skip_fade else \
            f"afade=t=out:st={max(0, d - 3):.3f}:d=3,"
        fc.append(f"[{k + 1}:a]aresample=48000,atrim=duration={d:.3f},"
                  f"afade=t=in:d=1.5,{fade_out}"
                  f"volume={gain:.1f}dB,adelay={int(s * 1000)}|{int(s * 1000)},"
                  f"apad,atrim=duration={total:.3f}[s{k}]")
        labels.append(f"[s{k}]")
    if labels:
        fc.append("".join(labels) +
                  f"amix=inputs={len(labels)}:normalize=0:duration=longest[beds]")
        fc.append(f"[beds][0:a]{DUCK}[bedsd]")
        fc.append(f"[0:a][bedsd]amix=inputs=2:normalize=0:duration=first,"
                  f"afade=t=out:st={total - 3:.2f}:d=3[am]")
    else:
        fc.append(f"[0:a]afade=t=out:st={total - 3:.2f}:d=3[am]")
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
    main(sys.argv[1] if len(sys.argv) > 1 else "v1")
