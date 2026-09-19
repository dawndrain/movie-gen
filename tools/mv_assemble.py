#!/usr/bin/env python3
"""Assemble a music-video from generated clips + the master track.

    python3 ../tools/mv_assemble.py outputs/video1 [--out X] [--label v1]

Reads spec_animatic.py from CWD. Per shot: use <clips>/<name>.mp4, else the
owning shot's clip (reused frames), else fall back to the Ken Burns still —
so a partially-generated batch still assembles end to end. Every clip is
muted, trimmed/padded to its exact cut window, and the master track is laid
over the whole picture.
"""
import argparse
import importlib.util
import subprocess
from pathlib import Path

PROJ = Path.cwd()
FPS, SS = 24, 2
SIZES = {"16:9": (1280, 720), "21:9": (1680, 720), "4:3": (960, 720)}


def load(name):
    s = importlib.util.spec_from_file_location(name, PROJ / f"{name}.py")
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def kb_filter(idx, W, H, dur, kb):
    if kb is None:
        return (f"[{idx}:v]scale={W}:{H}:force_original_aspect_ratio=increase,"
                f"crop={W}:{H},setsar=1,fps={FPS},trim=duration={dur:.3f},"
                f"setpts=PTS-STARTPTS[v{idx}];")
    n = max(int(round(dur * FPS)), 2)
    move = kb if kb in ("in", "out") else "in"
    amt = 0.045
    z = (f"(1+{amt}*on/{n-1})" if move == "in" else f"({1+amt}-{amt}*on/{n-1})")
    l, r = f"(W-W/{z})/2", f"(W+W/{z})/2"
    t, b = f"(H-H/{z})/2", f"(H+H/{z})/2"
    return (f"[{idx}:v]scale={W*SS}:{H*SS}:force_original_aspect_ratio=increase,"
            f"crop={W*SS}:{H*SS},fps={FPS},perspective=eval=frame:"
            f"interpolation=cubic:x0='{l}':y0='{t}':x1='{r}':y1='{t}':"
            f"x2='{l}':y2='{b}':x3='{r}':y3='{b}',scale={W}:{H},setsar=1,"
            f"trim=duration={dur:.3f},setpts=PTS-STARTPTS[v{idx}];")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clips")
    ap.add_argument("--out", default=None)
    ap.add_argument("--label", default="v1")
    ap.add_argument("--speed", type=float, default=1.0,
                    help="playback speedup for clips (e.g. 1.25); free "
                         "cure for dreamy slow-mo generations — stills "
                         "and the master track are unaffected")
    args = ap.parse_args()
    spec = load("spec_animatic")
    W, H = SIZES[spec.AR]
    clips = PROJ / args.clips

    owner = {}
    for name, tin, frame, kb in spec.SHOTS:
        if not frame:
            owner[f"frames/{name}.png"] = name

    inputs, parts, missing = [], [], []
    for i, (name, tin, frame, kb) in enumerate(spec.SHOTS):
        tout = spec.SHOTS[i + 1][1] if i + 1 < len(spec.SHOTS) else spec.END
        w = tout - tin
        fpath = frame if frame else f"frames/{name}.png"
        clip = clips / f"{name}.mp4"
        if not clip.exists() and fpath in owner:
            clip = clips / f"{owner[fpath]}.mp4"
        if clip.exists():
            off = getattr(spec, "OFFSETS", {}).get(name, 0.0)
            inputs += (["-ss", f"{off:.3f}"] if off else []) + ["-i", str(clip)]
            sp = (f"setpts=PTS/{args.speed:.3f}," if args.speed != 1.0 else "")
            # trim to window; if the clip runs short, clone the last frame
            parts.append(
                f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,"
                f"crop={W}:{H},setsar=1,fps={FPS},{sp}"
                f"tpad=stop_mode=clone:stop_duration={w:.3f},"
                f"trim=duration={w:.3f},setpts=PTS-STARTPTS[v{i}];")
        else:
            missing.append(name)
            inputs += ["-loop", "1", "-t", f"{w:.3f}", "-i", str(PROJ / fpath)]
            parts.append(kb_filter(i, W, H, w, kb))

    n = len(spec.SHOTS)
    graph = ("".join(parts)
             + "".join(f"[v{i}]" for i in range(n))
             + f"concat=n={n}:v=1:a=0[cat];[cat]format=yuv420p[vout]")
    work = PROJ / "outputs" / "_assemble"
    work.mkdir(parents=True, exist_ok=True)
    gfile = work / "graph.txt"
    gfile.write_text(graph)
    dest = Path(args.out) if args.out else (
        PROJ / "outputs" / "previews" / f"movie_{args.label}.mp4")
    dest.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-stats", *inputs,
           "-i", str(PROJ / spec.AUDIO),
           "-filter_complex_script", str(gfile),
           "-map", "[vout]", "-map", f"{n}:a",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
           "-c:a", "aac", "-b:a", "192k", "-shortest", str(dest)]
    if missing:
        print(f"still-frame fallback for {len(missing)}: {missing}")
    subprocess.run(cmd, check=True)
    print(dest)


if __name__ == "__main__":
    main()
