#!/usr/bin/env python3
"""Kling 3.0 vs Seedance 2.0 fast — BLIND round 2 (2026-07-26).

Round 3: AUDIO ON both sides, dialogue prompts — the speech test. Fixes round 1's tells: BOTH sides muted (kling --sound off, seedance
--no-audio), and blind copies are re-encoded to identical 480p/H.264 so
resolution and container reveal nothing. Fresh prompts, none reused.
Key: key_kling3_r3.txt — sealed until votes are in.
"""
import random
import shutil
import subprocess
import sys
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
OUT = HERE / "outputs" / "kling3_r3"
OUT.mkdir(parents=True, exist_ok=True)
BLIND = HERE / "blind_kling3_r3"
BLIND.mkdir(exist_ok=True)

PROMPTS = {
    "jacuzzi": "Several people are in a bubbling jacuzzi. One fat man says, \"I shouldn't have had so many beans\" and gets out of the tub, at which point it stops bubbling",
    "dinosaurus": "An ancient army stands menacingly. The camera pans to an opposing man riding a t-rex, who shouts \"For Dinosaurus!\" and charges straight at them",
    "farta": "A group of 300 Spartans stand poised for battle. Their leader shouts, \"This. Is. Farta!!\"",
    "eater": "A dude wearing a backwards baseball cap shouts, \"Eater, I choose you!\" He throws a ball, and then a fat man appears and starts chowing down on a heaping plate of food",
    "toes": "A fat man licks his orange toes several times before looking at the camera and saying, \"It's not like you don't do this too\"",
}


def make(name, model):
    dest = OUT / f"{name}_{model}.mp4"
    if dest.exists():
        return f"skip {dest.name}"
    if model == "kling":
        cmd = ["higgsfield", "generate", "create", "kling3_0",
               "--prompt", PROMPTS[name], "--duration", "8",
               "--mode", "std", "--sound", "on", "--wait"]
        for attempt in (1, 2, 3):
            r = subprocess.run(cmd, capture_output=True, text=True)
            urls = re.findall(r"https://\S+\.mp4", r.stdout + r.stderr)
            if r.returncode == 0 and urls:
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

# blind copies: identical encode — 480p, muted, same codec settings
rng = random.Random(929)
key_lines = []
page = ["<!DOCTYPE html><html><head><meta charset='utf-8'>",
        "<title>Kling 3.0 vs Seedance 2.0 fast — blind round 3 — AUDIO ON</title>",
        "<style>body{background:#111;color:#ddd;font-family:Georgia,serif;",
        "max-width:1000px;margin:2em auto;padding:0 1em}video{width:48%;",
        "background:#000}h2{font-weight:normal}</style></head><body>",
        "<h1>Blind round 2 — AUDIO ON both sides, both re-encoded to 480p</h1>",
        "<p>Vote left or right per pair. Key sealed in key_kling3_r3.txt.</p>"]
for i, name in enumerate(sorted(PROMPTS), 1):
    pair = [("kling", OUT / f"{name}_kling.mp4"),
            ("seedance", OUT / f"{name}_seedance.mp4")]
    rng.shuffle(pair)
    for side, (model, src) in zip("LR", pair):
        if src.exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
                            "-vf", "scale=-2:480", "-c:a", "aac", "-c:v", "libx264",
                            "-crf", "20", "-preset", "medium", "-r", "24",
                            str(BLIND / f"pair{i}_{side}.mp4")])
        key_lines.append(f"pair{i} {side} = {model}")
    page.append(f"<h2>pair {i} — {PROMPTS[name][:70]}…</h2>")
    page.append(f"<video controls preload='metadata' src='blind_kling3_r3/pair{i}_L.mp4'></video> ")
    page.append(f"<video controls preload='metadata' src='blind_kling3_r3/pair{i}_R.mp4'></video>")
page.append("</body></html>")
(HERE / "blind_kling3_r3.html").write_text("\n".join(page))
(HERE / "key_kling3_r3.txt").write_text("\n".join(key_lines) + "\n")
print("BLIND ROUND 2 READY: veo3_compare/blind_kling3_r3.html")
