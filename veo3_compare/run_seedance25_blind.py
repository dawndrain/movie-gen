#!/usr/bin/env python3
"""Seedance 2.5 vs Seedance 2.0 fast — BLIND round (2026-08-10).

First look at seedance_2_5 via the Higgsfield CLI (480p/720p only; 24 cr
vs 12 cr for 2.0-fast at 480p/8s). Five fresh veo3 prompts, none used in
any prior blind round; audio ON both sides; both re-encoded to identical
480p/H.264 so nothing but the content reveals the model.
Key: key_seedance25.txt — sealed until votes are in.
"""
import random
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
OUT = HERE / "outputs" / "seedance25"
OUT.mkdir(parents=True, exist_ok=True)
BLIND = HERE / "blind_seedance25"
BLIND.mkdir(exist_ok=True)

PROMPTS = {
    "australian": 'An Australian man is baking out in the wilderness, with a makeshift head cover made out of a shirt. He holds up a water bottle filled with yellow liquid and says, "I\'ve always wanted an excuse to do this," and then starts unscrewing the cap',
    "handfoot": "A group of dudes cheer on what looks like a battle robots match, except one of the combatants is a disembodied hand, and the other is a foot. The hand at foot leap at each other and grapple, interlocking fingers and toes",
    "yogurt": 'A giggling man wearing spandex runs around in a circle while yogurt overflows from his costume, and an annoyed woman strides after him and she shouts, "Stop taking all my yogurt"',
    # belly-drum prompt refused (nsfw filter, see PROJECT_LOG 2026-07-26b) — line 77 instead
    "keyboard": 'Two professional looking people type quickly on the same keyboard together, while the terminal on the screen streams with the result of a pip install. Their faces are extremely serious. One of them says, "I\'ve got his coordinates. Homing in on him now"',
    "victorians": "A group of Victorians are going for a trot, but they're all riding different animals, including a llama, goat, pony, and panda.",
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
# (seed 1810 dealt all five pairs same-side; 4242 gives a 3/2 mix)
rng = random.Random(4242)
key_lines = []
page = ["<!DOCTYPE html><html><head><meta charset='utf-8'>",
        "<title>Seedance 2.5 vs Seedance 2.0 fast — blind round</title>",
        "<style>body{background:#111;color:#ddd;font-family:Georgia,serif;",
        "max-width:1000px;margin:2em auto;padding:0 1em}video{width:48%;",
        "background:#000}h2{font-weight:normal}</style></head><body>",
        "<h1>Seedance 2.5 vs 2.0 fast — blind, audio on, identical 480p encodes</h1>",
        "<p>Vote left or right per pair. Key sealed in key_seedance25.txt.</p>"]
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
    page.append(f"<p style='color:#aaa;font-style:italic'>{PROMPTS[name]}</p>")
    page.append(f"<video controls preload='metadata' src='blind_seedance25/pair{i}_L.mp4'></video> ")
    page.append(f"<video controls preload='metadata' src='blind_seedance25/pair{i}_R.mp4'></video>")
page.append("</body></html>")
(HERE / "blind_seedance25.html").write_text("\n".join(page))
(HERE / "key_seedance25.txt").write_text("\n".join(key_lines) + "\n")
print("BLIND ROUND READY: veo3_compare/blind_seedance25.html")
