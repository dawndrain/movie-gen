#!/usr/bin/env python3
"""Pooled Nano Banana frame generation from a prompts spec. Skip-existing,
so re-running the same command IS the retry pass (pool_run convention).

    python3 ../tools/gen_frames.py frames_spec.py [--workers 4]

Spec module must define:
    AR = "16:9" | "21:9" | "4:3"
    RESOLUTION = "1k"            # 1k for animatic drafts, 2k for keepers
    FRAMES = {shot_name: prompt, ...}
Optional:
    REFS = {shot_name: ["anchors/x.png", ...]}   # --image refs per frame
    OUTDIR = "frames"                            # relative to spec dir
Frames land in <specdir>/<OUTDIR>/<shot_name>.png.
"""
import argparse
import importlib.util
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GEN = REPO / "gen.py"


def gen_one(name, prompt, ar, res, outdir, refs, specdir):
    out = outdir / f"{name}.png"
    if out.exists():
        return f"skip {name}"
    ref_args = []
    for rp in refs:
        ref_args += ["--image", str((specdir / rp).resolve())]
    for attempt in (1, 2):
        r = subprocess.run(
            [sys.executable, str(GEN), "image", prompt,
             "--resolution", res, "--aspect_ratio", ar, *ref_args],
            capture_output=True, text=True, cwd=str(REPO))
        lines = [l.strip() for l in r.stdout.splitlines() if l.strip()]
        src = Path(lines[-1]) if lines else None
        if r.returncode == 0 and src and src.exists():
            # Force RGB: Seedance rejects RGBA reference images server-side
            # with a bare "failed" status (found the hard way, 2026-07-23).
            conv = subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-i", str(src),
                 "-pix_fmt", "rgb24", str(out)])
            if conv.returncode != 0:
                shutil.copy(src, out)
            return f"OK   {name}"
    return f"FAIL {name}: {(r.stderr or r.stdout)[-200:]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    spec_path = Path(args.spec).resolve()
    s = importlib.util.spec_from_file_location("fspec", spec_path)
    mod = importlib.util.module_from_spec(s)
    s.loader.exec_module(mod)
    outdir = spec_path.parent / getattr(mod, "OUTDIR", "frames")
    outdir.mkdir(exist_ok=True)
    refs = getattr(mod, "REFS", {})

    todo = {n: p for n, p in mod.FRAMES.items()
            if not (outdir / f"{n}.png").exists()}
    print(f"{len(mod.FRAMES)} frames, {len(todo)} to generate")
    fails = 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = [pool.submit(gen_one, n, p, mod.AR, mod.RESOLUTION, outdir,
                            refs.get(n, []), spec_path.parent)
                for n, p in mod.FRAMES.items()]
        for f in futs:
            r = f.result()
            fails += r.startswith("FAIL")
            print(r, flush=True)
    if fails:
        sys.exit(f"{fails} FAILED — re-run to retry")


if __name__ == "__main__":
    main()
