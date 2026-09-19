#!/usr/bin/env python3
"""Round-5 stills (NBP): gary_football rebuild frames. Two waves —
gary_football_clap refs the new maul2 frame, so it generates after.
Skips existing; re-run = retry. Downscale into frames_sub/ happens at
shoot prep."""
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import round5_spec as r5

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
FRAMES = HERE / "frames"


def gen_img(job):
    name, aspect, prompt, refs = job
    out = FRAMES / f"{name}.png"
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
    wave1 = [j for j in r5.NEW_FRAMES if j[0] != "gary_football_clap"]
    wave2 = [j for j in r5.NEW_FRAMES if j[0] == "gary_football_clap"]
    with ThreadPoolExecutor(max_workers=4) as pool:
        for r in pool.map(gen_img, wave1):
            print(r, flush=True)
    # downscale maul2 for use as wave-2 ref (2k refs fail submission)
    m2k = FRAMES / "gary_football_maul2.png"
    msub = HERE / "frames_sub" / "gary_football_maul2.png"
    if m2k.exists() and not msub.exists():
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(m2k),
                        "-vf", "scale=1280:-2", str(msub)], check=True)
    for r in map(gen_img, wave2):
        print(r, flush=True)
