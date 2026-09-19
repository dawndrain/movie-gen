#!/usr/bin/env python3
"""Round-4 stills (NBP): genre cards, Ken Burns sepia set, entrance
frames, restages. Skips existing; re-run = retry. Clip start frames
downscaled into frames_sub/ afterward by make_round4_prep.py."""
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import round4_spec as r4

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
FRAMES = HERE / "frames"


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


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=4) as pool:
        for r in pool.map(
                lambda j: gen_img(FRAMES / f"{j[0]}.png", j[1], j[2], j[3]),
                r4.NEW_FRAMES):
            print(r, flush=True)
