#!/usr/bin/env python3
"""Slate-v2 new stills (tape cards + gray_whales restage) via gen.py.
Refs are paths relative to who_would_win/. Full-res -> frames/ (+ a copy in
boards/<ep>/), 1280 downscale of clip start frames -> frames_sub/.
Skips existing; re-run = retry."""
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import slate_spec2 as ss

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
FRAMES = HERE / "frames"
SUB = HERE / "frames_sub"

CLIP_FRAMES = {"gray_whales_b1_transit", "gray_whales_b3_flee"}


def make(name, aspect, prompt, refs):
    out = FRAMES / f"{name}.png"
    if not out.exists():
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
                break
            err = (res.stdout + res.stderr).strip()[-300:]
            print(f"retry {name} ({attempt}): {err}", flush=True)
        else:
            return f"FAIL {name}"
    ep = next(e for e in ss.EPISODES if name.startswith(e))
    board = HERE / "boards" / ep / f"{name[len(ep) + 1:]}.png"
    if not board.exists():
        shutil.copy(out, board)
    if name in CLIP_FRAMES:
        subp = SUB / f"{name}.png"
        if not subp.exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(out),
                            "-vf", "scale=1280:-2", str(subp)], check=True)
    return f"OK   {name}"


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=3) as pool:
        for r in pool.map(lambda j: make(*j), ss.NEW_FRAMES):
            print(r, flush=True)
