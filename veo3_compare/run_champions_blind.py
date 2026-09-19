#!/usr/bin/env python3
"""Champions round (2026-08-10): Gemini Omni Flash vs MiniMax H3 vs
Seedance 2.0 fast — the arena top-3, blind.

Round 2's five prompts, FRESH s20 rolls (reusing round 2's would let a
voter who saw that page identify the repeated clip). Each prompt is one
shuffled A/B/C triple — pick the best per row. All three re-encoded to
identical 480p/H.264 clamped to 8.000s (gemini is 720p-native, minimax
2K-native — resolution must not vote). Audio on everywhere (neither
challenger has a mute switch). Per-job wall-clock printed as TIMING
lines (includes Higgsfield queue + poll, not pure inference).
Key: key_champions.txt — sealed until votes are in.
"""
import random
import re
import subprocess
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "outputs" / "champions"
OUT.mkdir(parents=True, exist_ok=True)
BLIND = HERE / "blind_champions"
BLIND.mkdir(exist_ok=True)

PROMPTS = {
    "parachute": 'A man in a helicopter looks at the camera and says "This prank is going to be epic," and then cuts a hole in a parachute',
    "skydivers": 'A family free falls through the sky, the air rushing around them. The son, a dude in college, has a very bored expression on his face and asks, "Are we there yet?"',
    "climber": 'A muscled rock climber climbs along the bottom of a large bridge using only his hands, as his feet dangle over the water. He says, "there has got to be a better way to do this"',
    "pigrace": "A group of pigs race through each other through a race course with trees on the sides. One of the pigs jumps over a very short ledge in slow motion",
    "plates": "A woman in the kitchen with a stack of clean plates. She keeps picking up a new plate and washing it, but in the process each plate gets very dirty",
}

MODELS = {
    "gem": ["gemini_omni", "--resolution", "720p"],
    "mmx": ["minimax_h3", "--resolution", "2K"],
    "s20": ["seedance_2_0", "--resolution", "480p", "--mode", "fast"],
}


def make(name, model):
    dest = OUT / f"{name}_{model}.mp4"
    if dest.exists():
        return f"skip {dest.name}"
    cmd = (["higgsfield", "generate", "create", MODELS[model][0],
            "--prompt", PROMPTS[name]] + MODELS[model][1:]
           + ["--duration", "8", "--aspect_ratio", "16:9", "--wait"])
    for attempt in (1, 2, 3):
        t0 = time.monotonic()
        r = subprocess.run(cmd, capture_output=True, text=True)
        dt = time.monotonic() - t0
        urls = re.findall(r"https://\S+\.mp4", r.stdout + r.stderr)
        if r.returncode == 0 and urls:
            urllib.request.urlretrieve(urls[-1], dest)
            return f"done {dest.name}  TIMING {model} {name} {dt:.0f}s"
        print(f"attempt {attempt} failed {dest.name} ({dt:.0f}s): "
              + (r.stdout + r.stderr).strip().splitlines()[-1], flush=True)
    return f"FAILED {dest.name}"


jobs = [(n, m) for n in PROMPTS for m in MODELS]
with ThreadPoolExecutor(max_workers=4) as ex:
    for res in ex.map(lambda j: make(*j), jobs):
        print(res, flush=True)

# blind triples: identical encode — 480p, audio kept, clamped to 8s
# (seed 510 pre-simulated: every model lands in every A/B/C slot at least once)
rng = random.Random(510)
key_lines = []
page = ["<!DOCTYPE html><html><head><meta charset='utf-8'>",
        "<title>Arena top-3, blind — pick the best per row</title>",
        "<style>body{background:#111;color:#ddd;font-family:Georgia,serif;",
        "max-width:1200px;margin:2em auto;padding:0 1em}video{width:32%;",
        "background:#000}h2{font-weight:normal}p.prompt{color:#aaa;",
        "font-style:italic}span.slot{color:#888;font-size:0.9em;",
        "margin-right:29%}</style></head><body>",
        "<h1>Champions round — arena top 3, blind, audio on, identical 480p encodes</h1>",
        "<p>Three models per row, shuffled per row: pick the BEST (and worst, "
        "if one stands out). Key sealed in key_champions.txt.</p>"]
for i, name in enumerate(sorted(PROMPTS), 1):
    triple = list(MODELS)
    rng.shuffle(triple)
    row = []
    for slot, model in zip("ABC", triple):
        src = OUT / f"{name}_{model}.mp4"
        if src.exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
                            "-vf", "scale=-2:480", "-c:a", "aac", "-c:v", "libx264",
                            "-crf", "20", "-preset", "medium", "-r", "24", "-t", "8",
                            str(BLIND / f"row{i}_{slot}.mp4")])
        key_lines.append(f"row{i} {slot} = {model}")
        row.append(f"<video controls preload='metadata' src='blind_champions/row{i}_{slot}.mp4'></video>")
    page.append(f"<h2>row {i}</h2>")
    page.append(f"<p class='prompt'>{PROMPTS[name]}</p>")
    page.append("<div><span class='slot'>A</span><span class='slot'>B</span>"
                "<span class='slot'>C</span></div>")
    page.append(" ".join(row))
page.append("</body></html>")
(HERE / "blind_champions.html").write_text("\n".join(page))
(HERE / "key_champions.txt").write_text("\n".join(key_lines) + "\n")
print("CHAMPIONS ROUND READY: veo3_compare/blind_champions.html")
