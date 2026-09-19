#!/usr/bin/env python3
"""Resolution round (2026-08-10): Seedance 2.0 fast, 480p vs 720p — does
generation resolution change CONTENT, or is resolution literally the
only difference?

Five fresh veo3 prompts on a face-count gradient (crowd -> crowd ->
group -> two faces -> no faces), per the playbook's face-budget rule —
if 720p wins anywhere at normalized delivery, it should be the crowds.

Two viewing conditions:
  (a) blind_res.html      — both sides re-encoded to identical 480p,
      shuffled, key sealed: tests whether 720p GENERATION composes
      better even when delivered at 480p.
  (b) res_native.html     — same takes at native resolution, honestly
      labeled (sharpness is the variable, so it can't be blinded):
      tests whether the delivered sharpness itself is worth 2.3x.
Key: key_res.txt — sealed until (a) votes are in. Vote (a) BEFORE
opening (b).
"""
import random
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
OUT = HERE / "outputs" / "res_round"
OUT.mkdir(parents=True, exist_ok=True)
BLIND = HERE / "blind_res"
BLIND.mkdir(exist_ok=True)

PROMPTS = {
    "moletown": "An underground city, in which mole-like people walk around",
    "zombies": "People walk around with a zombie-like look on their eyes, while maggots crawl out of their ears, and fifty-foot tall, slender, black creatures stride overhead",
    "kids1880s": "A group of children from the 1880's huddle around an ancient looking television all playing video games together",
    "boxers": "Two exhausted men feebly throw a couple punches at each other before interlocking arms and exhaustedly collapsing to the floor",
    "lakerain": "There's a barren lake bed. A powerful rain starts falling and the lake quickly fills up",
}


def make(name, res):
    dest = OUT / f"{name}_{res}.mp4"
    if dest.exists():
        return f"skip {dest.name}"
    cmd = [sys.executable, str(GEN), "video", PROMPTS[name],
           "--resolution", res[1:] + "p", "--duration", "8"]
    for attempt in (1, 2, 3):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            shutil.copy(r.stdout.strip().splitlines()[-1], dest)
            return f"done {dest.name}"
        time.sleep(20)  # champions round may be holding seedance slots
    return f"FAILED {dest.name}"


jobs = [(n, r) for n in PROMPTS for r in ("r480", "r720")]
with ThreadPoolExecutor(max_workers=3) as ex:
    for res in ex.map(lambda j: make(*j), jobs):
        print(res, flush=True)

# (a) blind page: identical encode — 480p, audio kept, clamped to 8s
# (seed 700 pre-simulated: 3/2 side mix)
rng = random.Random(700)
key_lines = []
page = ["<!DOCTYPE html><html><head><meta charset='utf-8'>",
        "<title>Seedance 2.0 fast: 480p vs 720p generation — blind</title>",
        "<style>body{background:#111;color:#ddd;font-family:Georgia,serif;",
        "max-width:1000px;margin:2em auto;padding:0 1em}video{width:48%;",
        "background:#000}h2{font-weight:normal}p.prompt{color:#aaa;",
        "font-style:italic}</style></head><body>",
        "<h1>480p vs 720p generation, both delivered at 480p — blind</h1>",
        "<p>Vote left or right per pair. Key sealed in key_res.txt. "
        "Vote here BEFORE opening res_native.html.</p>"]
for i, name in enumerate(sorted(PROMPTS), 1):
    pair = [("r480", OUT / f"{name}_r480.mp4"),
            ("r720", OUT / f"{name}_r720.mp4")]
    rng.shuffle(pair)
    for side, (res, src) in zip("LR", pair):
        if src.exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
                            "-vf", "scale=-2:480", "-c:a", "aac", "-c:v", "libx264",
                            "-crf", "20", "-preset", "medium", "-r", "24", "-t", "8",
                            str(BLIND / f"pair{i}_{side}.mp4")])
        key_lines.append(f"pair{i} {side} = {res}")
    page.append(f"<h2>pair {i}</h2>")
    page.append(f"<p class='prompt'>{PROMPTS[name]}</p>")
    page.append(f"<video controls preload='metadata' src='blind_res/pair{i}_L.mp4'></video> ")
    page.append(f"<video controls preload='metadata' src='blind_res/pair{i}_R.mp4'></video>")
page.append("</body></html>")
(HERE / "blind_res.html").write_text("\n".join(page))
(HERE / "key_res.txt").write_text("\n".join(key_lines) + "\n")

# (b) native page: sighted, labeled — sharpness is the variable here
page = ["<!DOCTYPE html><html><head><meta charset='utf-8'>",
        "<title>Seedance 2.0 fast: 480p vs 720p — native resolution</title>",
        "<style>body{background:#111;color:#ddd;font-family:Georgia,serif;",
        "max-width:1400px;margin:2em auto;padding:0 1em}video{width:48%;",
        "background:#000}h2{font-weight:normal}p.prompt{color:#aaa;",
        "font-style:italic}</style></head><body>",
        "<h1>Same takes at native resolution — 480p left, 720p right (labeled, "
        "not blind)</h1>",
        "<p>Open only after voting blind_res.html.</p>"]
for i, name in enumerate(sorted(PROMPTS), 1):
    page.append(f"<h2>pair {i}</h2>")
    page.append(f"<p class='prompt'>{PROMPTS[name]}</p>")
    page.append(f"<video controls preload='metadata' src='outputs/res_round/{name}_r480.mp4'></video> ")
    page.append(f"<video controls preload='metadata' src='outputs/res_round/{name}_r720.mp4'></video>")
page.append("</body></html>")
(HERE / "res_native.html").write_text("\n".join(page))
print("RES ROUND READY: veo3_compare/blind_res.html then res_native.html")
