#!/usr/bin/env python3
"""Generic music-video animatic builder (Homo Sapien recipe, spec-driven).

Every start frame held for exactly its cut window against the real master
track, hard cuts on the beat, lyrics burned as subtitles, quiver-free
perspective Ken Burns (copied from homo_sapien/animatic.py — see the quiver
bug post-mortem there; zoompan is never the answer).

    python3 ../tools/mv_animatic.py spec_animatic.py [--out X] [--no-kenburns]

The spec module (loaded from its own directory) must define:
    AUDIO  = "audio/song.m4a"      # master track, relative to spec dir
    END    = 160.3                 # clock end of the last shot (song end)
    AR     = "16:9" | "21:9" | "4:3"
    SHOTS  = [(name, t_in, frame_or_None, kb), ...]
             # frame_or_None: relative path; None -> frames/<name>.png
             # (point several shots at one file to reuse a frame — chorus
             #  repeats read as deliberate and cost nothing)
             # kb: "in" | "out" | None (locked off) | "auto" (alternate)
    LYRICS = [(start, end, text), ...]   # optional; burned as subtitles
"""
import argparse
import importlib.util
import subprocess
import sys
from pathlib import Path

FPS, SS = 24, 2
SIZES = {"16:9": (1280, 720), "21:9": (1680, 720), "4:3": (960, 720)}
FONT_STYLE = ("FontName=Helvetica,FontSize=23,PrimaryColour=&H00FFFFFF,"
              "OutlineColour=&HC0000000,BorderStyle=1,Outline=2,Shadow=1,"
              "Alignment=2,MarginV=36,Bold=1")


def srt_time(t: float) -> str:
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"


def kenburns(idx, W, H, dur, move):
    n = max(int(round(dur * FPS)), 2)
    if move is None:
        return (f"[{idx}:v]scale={W}:{H}:force_original_aspect_ratio=increase,"
                f"crop={W}:{H},setsar=1,fps={FPS},trim=duration={dur:.3f},"
                f"setpts=PTS-STARTPTS[v{idx}];")
    amt = 0.045
    z = (f"(1+{amt}*on/{n-1})" if move == "in"
         else f"({1+amt}-{amt}*on/{n-1})")
    l, r = f"(W-W/{z})/2", f"(W+W/{z})/2"
    t, b = f"(H-H/{z})/2", f"(H+H/{z})/2"
    return (
        f"[{idx}:v]scale={W*SS}:{H*SS}:force_original_aspect_ratio=increase,"
        f"crop={W*SS}:{H*SS},fps={FPS},"
        f"perspective=eval=frame:interpolation=cubic:"
        f"x0='{l}':y0='{t}':x1='{r}':y1='{t}':"
        f"x2='{l}':y2='{b}':x3='{r}':y3='{b}',"
        f"scale={W}:{H},setsar=1,trim=duration={dur:.3f},"
        f"setpts=PTS-STARTPTS[v{idx}];")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", default=None)
    ap.add_argument("--no-kenburns", action="store_true")
    args = ap.parse_args()

    spec_path = Path(args.spec).resolve()
    proj = spec_path.parent
    s = importlib.util.spec_from_file_location("mvspec", spec_path)
    mod = importlib.util.module_from_spec(s)
    s.loader.exec_module(mod)

    W, H = SIZES[mod.AR]
    out_dir = proj / "outputs" / "previews"
    work = proj / "outputs" / "_animatic"
    out_dir.mkdir(parents=True, exist_ok=True)
    work.mkdir(parents=True, exist_ok=True)
    dest = Path(args.out) if args.out else out_dir / "animatic_v1.mp4"

    # resolve frames + hold windows (hold = own in-point to NEXT in-point;
    # a concat list has no timeline — gaps would silently collapse)
    plan = []
    for i, (name, tin, frame, kb) in enumerate(mod.SHOTS):
        nxt = mod.SHOTS[i + 1][1] if i + 1 < len(mod.SHOTS) else mod.END
        f = proj / (frame if frame else f"frames/{name}.png")
        if kb == "auto":
            kb = "in" if i % 2 == 0 else "out"
        plan.append((name, f, nxt - tin, kb))
    missing = [str(f) for _, f, _, _ in plan if not f.exists()]
    if missing:
        raise SystemExit("missing frames:\n" + "\n".join(missing))

    subs = ""
    lyrics = getattr(mod, "LYRICS", [])
    if lyrics:
        srt = work / "lyrics.srt"
        srt.write_text("".join(
            f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{txt}\n\n"
            for i, (a, b, txt) in enumerate(lyrics, 1)))
        subs = f",subtitles='{srt.as_posix()}':force_style='{FONT_STYLE}'"

    inputs, parts = [], []
    for i, (name, f, dur, kb) in enumerate(plan):
        inputs += ["-loop", "1", "-t", f"{dur:.3f}", "-i", str(f)]
        parts.append(kenburns(i, W, H, dur, None if args.no_kenburns else kb))
    graph = ("".join(parts)
             + "".join(f"[v{i}]" for i in range(len(plan)))
             + f"concat=n={len(plan)}:v=1:a=0[cat];"
             + f"[cat]format=yuv420p{subs}[vout]")
    gfile = work / "kb_graph.txt"
    gfile.write_text(graph)
    audio = proj / mod.AUDIO
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-stats", *inputs,
           "-i", str(audio),
           "-filter_complex_script", str(gfile),
           "-map", "[vout]", "-map", f"{len(plan)}:a",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
           "-c:a", "aac", "-b:a", "192k", "-shortest", str(dest)]
    locked = sum(1 for *_, kb in plan if kb is None)
    print(f"{len(plan)} shots ({locked} locked off), {W}x{H}, "
          f"{sum(d for *_, d, _ in [(0,0,d,k) for _,_,d,k in plan]):.0f}s")
    subprocess.run(cmd, check=True)
    print(dest)


if __name__ == "__main__":
    main()
