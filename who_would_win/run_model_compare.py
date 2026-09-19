#!/usr/bin/env python3
"""Physics shoot-out: the two problem action shots across 4 alt models
plus the Seedance 2.0 fast house baseline, all image-to-video from the
SAME start frame and prompt.

Cost discipline (playbook: `generate cost` lies): the first job of each
unfamiliar model runs SOLO with an account-balance diff printed before
the rest of that model's jobs are allowed.

Outputs: outputs/compare/<shot>_<model>.mp4, physics_compare.html
(anonymized A-E per shot), key_physics.txt (sealed).
"""
import random
import re
import subprocess
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec

HERE = Path(__file__).parent
OUT = HERE / "outputs" / "compare"
OUT.mkdir(parents=True, exist_ok=True)

SHOTS = ["g3_takedown", "d4_finish"]
PROMPTS = {c[0]: c[2] for c in spec.CLIPS if c[0] in SHOTS}

MODELS = {
    "s20fast": ["seedance_2_0", "--resolution", "480p", "--mode", "fast",
                "--no-audio"],
    "kling3": ["kling3_0", "--mode", "std", "--sound", "off"],
    "mmxh3": ["minimax_h3", "--resolution", "2K"],
    "veo31": ["veo3_1", "--variant", "veo-3-1-fast", "--quality", "basic"],
    "wan30": ["wan3_0", "--resolution", "720p", "--generate_audio", "false"],
}


def balance() -> float:
    r = subprocess.run(["higgsfield", "account", "status"],
                       capture_output=True, text=True)
    m = re.search(r"([\d.]+) credits", r.stdout + r.stderr)
    return float(m.group(1)) if m else -1.0


def make(shot, model):
    dest = OUT / f"{shot}_{model}.mp4"
    if dest.exists():
        return f"skip {dest.name}"
    cmd = (["higgsfield", "generate", "create", MODELS[model][0],
            "--prompt", PROMPTS[shot]] + MODELS[model][1:]
           + ["--duration", "8", "--aspect_ratio", "16:9",
              "--start-image", str(HERE / "frames_sub" / f"{shot}.png"),
              "--wait"])
    for attempt in (1, 2, 3):
        t0 = time.monotonic()
        r = subprocess.run(cmd, capture_output=True, text=True)
        dt = time.monotonic() - t0
        urls = re.findall(r"https://\S+\.mp4", r.stdout + r.stderr)
        if r.returncode == 0 and urls:
            urllib.request.urlretrieve(urls[-1], dest)
            return f"done {dest.name}  TIMING {model} {dt:.0f}s"
        tail = (r.stdout + r.stderr).strip().splitlines()
        print(f"attempt {attempt} failed {dest.name} ({dt:.0f}s): "
              + (tail[-1] if tail else "?"), flush=True)
    return f"FAILED {dest.name}"


def page():
    rng = random.Random(826)
    key, rows = [], []
    for shot in SHOTS:
        models = [m for m in MODELS if (OUT / f"{shot}_{m}.mp4").exists()]
        rng.shuffle(models)
        cells = []
        for slot, m in zip("ABCDE", models):
            enc = OUT / f"blind_{shot}_{slot}.mp4"
            if not enc.exists():
                subprocess.run(
                    ["ffmpeg", "-nostdin", "-y", "-v", "error",
                     "-i", str(OUT / f"{shot}_{m}.mp4"),
                     "-vf", "scale=-2:480,fps=24", "-an",
                     "-c:v", "libx264", "-crf", "20", "-t", "8", str(enc)],
                    check=True)
            key.append(f"{shot} {slot} = {m}")
            cells.append(f"<div><b>{slot}</b><br>"
                         f"<video controls preload=metadata "
                         f"src='outputs/compare/{enc.name}'></video></div>")
        rows.append(f"<h2>{shot}</h2><div class=row>{''.join(cells)}</div>")
    (HERE / "physics_compare.html").write_text(
        "<meta charset=utf-8><title>WWW physics blind</title>"
        "<style>body{background:#111;color:#ddd;font-family:sans-serif;"
        "max-width:1400px;margin:2em auto;padding:0 1em}"
        ".row{display:flex;gap:8px;flex-wrap:wrap}.row div{flex:1;"
        "min-width:250px}video{width:100%}</style>"
        "<h1>Physics blind — same frame, same prompt, five models</h1>"
        "<p>Judge PHYSICS: momentum, weight, no glitching through "
        "objects, no unwanted slow motion. Key sealed in "
        "key_physics.txt.</p>" + "".join(rows))
    (HERE / "key_physics.txt").write_text("\n".join(key) + "\n")
    print("physics_compare.html + key_physics.txt written")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "page":
        page()
        sys.exit(0)
    # cost probe: one solo job per unfamiliar model, balance-diffed
    for model in ["kling3", "mmxh3", "veo31", "wan30"]:
        b0 = balance()
        print(make(SHOTS[0], model), flush=True)
        b1 = balance()
        print(f"COST {model}: {b0 - b1:.1f} credits (balance {b1:.1f})",
              flush=True)
        if b0 - b1 > 150:
            print(f"!! {model} too expensive, skipping its second shot")
            MODELS.pop(model)
    jobs = [(s, m) for s in SHOTS for m in MODELS
            if not (OUT / f"{s}_{m}.mp4").exists()]
    with ThreadPoolExecutor(max_workers=4) as ex:
        for res in ex.map(lambda j: make(*j), jobs):
            print(res, flush=True)
    page()
