#!/usr/bin/env python3
"""Kling 3.0 vs Seedance 2.0 fast — 5-prompt BLIND test (2026-07-26).

Five fresh prompts from the veo3 montage list (disjoint from the ten used
in the std-vs-fast blind). Kling: std mode, 8s, sound off (native 720p).
Seedance: fast, 480p, 8s, no audio. Outputs land in outputs/kling3/, then
get shuffled into blind pair names; the answer key goes to key_kling3.txt
(do not open until votes are cast).
"""
import random
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
OUT = HERE / "outputs" / "kling3"
OUT.mkdir(parents=True, exist_ok=True)
BLIND = HERE / "blind_kling3"
BLIND.mkdir(exist_ok=True)

PROMPTS = {
    "monsters": "A man putters around into his dark bedroom. He turns on the light, and then it's revealed that there's a group of monsters that were waiting for him!",
    "handstand": "A man taking his dog for a walk, except the dog is walking on two legs, and the man is walking on his hands. A woman comes into the shot also walking on her hands towards them",
    "coffeeflames": "A woman sits at a table drinking a cup of coffee, while the entire room is engulfed in giant flames. She turns the page of her paper",
    "somersault": "Several competitors are lined up at the top of a hill. A ref shoots a starting gun, and then the competitors all start somersaulting down the hill as quickly as they can",
    "toys": "A bunch of sentient toys are playing with each other. Someone opens the door, and then they all fall to the floor before the person can see them",
}


def make(name, model):
    dest = OUT / f"{name}_{model}.mp4"
    if dest.exists():
        return f"skip {dest.name}"
    if model == "kling":
        cmd = ["higgsfield", "generate", "create", "kling3_0",
               "--prompt", PROMPTS[name], "--duration", "8",
               "--mode", "std", "--sound", "off", "--wait"]
        for attempt in (1, 2, 3):
            r = subprocess.run(cmd, capture_output=True, text=True)
            out = r.stdout + r.stderr
            import re
            urls = re.findall(r"https://\S+\.mp4", out)
            if r.returncode == 0 and urls:
                import urllib.request
                urllib.request.urlretrieve(urls[-1], dest)
                return f"done {dest.name}"
        return f"FAILED {dest.name}"
    else:
        cmd = [sys.executable, str(GEN), "video", PROMPTS[name],
               "--resolution", "480p", "--duration", "8"]
        for attempt in (1, 2, 3):
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode == 0 and r.stdout.strip():
                shutil.copy(r.stdout.strip().splitlines()[-1], dest)
                return f"done {dest.name}"
        return f"FAILED {dest.name}"


jobs = [(n, m) for n in PROMPTS for m in ("kling", "seedance")]
with ThreadPoolExecutor(max_workers=4) as ex:
    for res in ex.map(lambda j: make(*j), jobs):
        print(res, flush=True)

# shuffle into blind pairs
rng = random.Random(20260726)
key_lines = []
page = ["<!DOCTYPE html><html><head><meta charset='utf-8'>",
        "<title>Kling 3.0 vs Seedance 2.0 fast — blind</title>",
        "<style>body{background:#111;color:#ddd;font-family:Georgia,serif;",
        "max-width:1000px;margin:2em auto;padding:0 1em}video{width:48%;",
        "background:#000}h2{font-weight:normal}</style></head><body>",
        "<h1>Blind: Kling 3.0 (std) vs Seedance 2.0 (fast) — 8s each</h1>",
        "<p>Vote left or right per pair. Key in key_kling3.txt — no peeking.</p>"]
for i, name in enumerate(sorted(PROMPTS), 1):
    pair = [("kling", OUT / f"{name}_kling.mp4"),
            ("seedance", OUT / f"{name}_seedance.mp4")]
    rng.shuffle(pair)
    for side, (model, src) in zip("LR", pair):
        if src.exists():
            shutil.copy(src, BLIND / f"pair{i}_{side}.mp4")
        key_lines.append(f"pair{i} {side} = {model}")
    page.append(f"<h2>pair {i} — {PROMPTS[name][:70]}…</h2>")
    page.append(f"<video controls preload='metadata' src='blind_kling3/pair{i}_L.mp4'></video> ")
    page.append(f"<video controls preload='metadata' src='blind_kling3/pair{i}_R.mp4'></video>")
page.append("</body></html>")
(HERE / "blind_kling3.html").write_text("\n".join(page))
(HERE / "key_kling3.txt").write_text("\n".join(key_lines) + "\n")
print("BLIND PAGE READY: veo3_compare/blind_kling3.html")
