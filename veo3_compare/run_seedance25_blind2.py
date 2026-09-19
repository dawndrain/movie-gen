#!/usr/bin/env python3
"""Seedance 2.5 vs Seedance 2.0 fast — BLIND round 2 (2026-08-10).

Round 1 verdict: 2.0-fast 4-1 (Dawn); Alexis agreed except pair 1.
Five more fresh veo3 prompts (three dialogue, a physics paradox, an
animal/slow-mo test). Same protocol: audio on, both sides re-encoded to
identical 480p/H.264 and clamped to 8.000s (source duration is a model
fingerprint), shuffle seed pre-simulated for a mixed L/R deal.
Key: key_seedance25_r2.txt — sealed until votes are in.
"""
import random
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
OUT = HERE / "outputs" / "seedance25_r2"
OUT.mkdir(parents=True, exist_ok=True)
BLIND = HERE / "blind_seedance25_r2"
BLIND.mkdir(exist_ok=True)

PROMPTS = {
    "parachute": 'A man in a helicopter looks at the camera and says "This prank is going to be epic," and then cuts a hole in a parachute',
    "skydivers": 'A family free falls through the sky, the air rushing around them. The son, a dude in college, has a very bored expression on his face and asks, "Are we there yet?"',
    "climber": 'A muscled rock climber climbs along the bottom of a large bridge using only his hands, as his feet dangle over the water. He says, "there has got to be a better way to do this"',
    "pigrace": "A group of pigs race through each other through a race course with trees on the sides. One of the pigs jumps over a very short ledge in slow motion",
    "plates": "A woman in the kitchen with a stack of clean plates. She keeps picking up a new plate and washing it, but in the process each plate gets very dirty",
}


def make(name, model):
    dest = OUT / f"{name}_{model}.mp4"
    if dest.exists():
        return f"skip {dest.name}"
    cmd = [sys.executable, str(GEN), "video", PROMPTS[name],
           "--resolution", "480p", "--duration", "8"]
    if model == "s25":  # --std: 2.5 has no fast/std mode enum, don't send one
        cmd += ["--model", "seedance_2_5", "--std"]
    for attempt in (1, 2, 3):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            shutil.copy(r.stdout.strip().splitlines()[-1], dest)
            return f"done {dest.name}"
    return f"FAILED {dest.name}"


jobs = [(n, m) for n in PROMPTS for m in ("s25", "s20")]
with ThreadPoolExecutor(max_workers=4) as ex:
    for res in ex.map(lambda j: make(*j), jobs):
        print(res, flush=True)

# blind copies: identical encode — 480p, audio kept, same codec settings
# (seed 100 pre-simulated: 3/2 L-side mix)
rng = random.Random(100)
key_lines = []
page = ["<!DOCTYPE html><html><head><meta charset='utf-8'>",
        "<title>Seedance 2.5 vs Seedance 2.0 fast — blind round 2</title>",
        "<style>body{background:#111;color:#ddd;font-family:Georgia,serif;",
        "max-width:1000px;margin:2em auto;padding:0 1em}video{width:48%;",
        "background:#000}h2{font-weight:normal}p.prompt{color:#aaa;",
        "font-style:italic}</style></head><body>",
        "<h1>Seedance 2.5 vs 2.0 fast — blind round 2, audio on, identical 480p encodes</h1>",
        "<p>Vote left or right per pair. Key sealed in key_seedance25_r2.txt.</p>"]
for i, name in enumerate(sorted(PROMPTS), 1):
    pair = [("s25", OUT / f"{name}_s25.mp4"),
            ("s20", OUT / f"{name}_s20.mp4")]
    rng.shuffle(pair)
    for side, (model, src) in zip("LR", pair):
        if src.exists():
            # -t 8: source durations differ by model (8.080 vs 8.064s) — a probe tell
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
                            "-vf", "scale=-2:480", "-c:a", "aac", "-c:v", "libx264",
                            "-crf", "20", "-preset", "medium", "-r", "24", "-t", "8",
                            str(BLIND / f"pair{i}_{side}.mp4")])
        key_lines.append(f"pair{i} {side} = {model}")
    page.append(f"<h2>pair {i}</h2>")
    page.append(f"<p class='prompt'>{PROMPTS[name]}</p>")
    page.append(f"<video controls preload='metadata' src='blind_seedance25_r2/pair{i}_L.mp4'></video> ")
    page.append(f"<video controls preload='metadata' src='blind_seedance25_r2/pair{i}_R.mp4'></video>")
page.append("</body></html>")
(HERE / "blind_seedance25_r2.html").write_text("\n".join(page))
(HERE / "key_seedance25_r2.txt").write_text("\n".join(key_lines) + "\n")
print("BLIND ROUND 2 READY: veo3_compare/blind_seedance25_r2.html")
