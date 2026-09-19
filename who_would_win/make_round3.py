#!/usr/bin/env python3
"""Round-3 stills: pilot anchors first (frames ref them), then all new
frames for slate_spec3 + pilots2_spec. Slate frames also archived into
boards/<ep>/; clip start frames downscaled into frames_sub/.
Skips existing; re-run = retry."""
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import slate_spec3 as s3
import pilots2_spec as p2

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
ANCH = HERE / "anchors"
FRAMES = HERE / "frames"
SUB = HERE / "frames_sub"

CLIP_FRAMES = {c[0] for c in s3.CLIPS} | {c[0] for c in p2.CLIPS}
SLATE_EPS = list(s3.EPISODES)


def gen_img(out: Path, aspect: str, prompt: str, refs):
    if out.exists():
        return f"skip {out.stem}"
    cmd = [sys.executable, str(GEN), "image", prompt,
           "--resolution", "2k", "--aspect_ratio", aspect]
    for r in refs:
        cmd += ["--image", str(HERE / r)]
    err = ""
    for attempt in (1, 2, 3):
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and res.stdout.strip():
            src = Path(res.stdout.strip().splitlines()[-1])
            shutil.copy(src, out)
            return f"OK   {out.stem}"
        err = (res.stdout + res.stderr).strip()[-300:]
        print(f"retry {out.stem} ({attempt}): {err}", flush=True)
    return f"FAIL {out.stem}"


def frame_job(name, aspect, prompt, refs):
    out = FRAMES / f"{name}.png"
    r = gen_img(out, aspect, prompt, refs)
    if not out.exists():
        return r
    ep = next((e for e in SLATE_EPS if name.startswith(e)), None)
    if ep:
        board = HERE / "boards" / ep / f"{name[len(ep) + 1:]}.png"
        if not board.exists():
            shutil.copy(out, board)
    if name in CLIP_FRAMES:
        subp = SUB / f"{name}.png"
        if not subp.exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(out),
                            "-vf", "scale=1280:-2", str(subp)], check=True)
    return r


if __name__ == "__main__":
    # stage 1: anchors (serial-ish, frames depend on them)
    with ThreadPoolExecutor(max_workers=2) as pool:
        for r in pool.map(
                lambda j: gen_img(ANCH / f"{j[0]}.png", j[1], j[2], j[3]),
                p2.ANCHORS2):
            print(r, flush=True)
    # stage 2: all frames
    jobs = list(s3.NEW_FRAMES) + list(p2.NEW_FRAMES)
    with ThreadPoolExecutor(max_workers=3) as pool:
        for r in pool.map(lambda j: frame_job(*j), jobs):
            print(r, flush=True)
