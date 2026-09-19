#!/usr/bin/env python3
"""Emu v5 assets: reused-VO copies, NBP epic frames, SFX, Sonilo score.
Skips existing; re-run = retry."""
import json
import re
import shutil
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import emu5_spec as e5

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
FRAMES = HERE / "frames"
VO5 = HERE / "vo5"
SFX = HERE / "sfx"
MUS = HERE / "music"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

# vo4 originals whose text is unchanged in emu5_spec.LINES
VO_COPIES = {
    "emu5_t0_title_0_ann.mp3": "vo4/emu_t0_title2_0_ann.mp3",
    "emu5_ridge_0_ann.mp3": "vo4/emu_kb_wheat_0_ann.mp3",
    "emu5_deploy_0_letters.mp3": "vo4/emu_kb_soldiers_0_letters.mp3",
    "emu_kb_wiki_0_ann.mp3": "vo4/emu_kb_wiki_0_ann.mp3",
    "emu5_z_winner_1_ann.mp3": "vo4/emu_z_winner2_0_ann.mp3",
}

SOUNDS = {
    "lewis_burst": (5.0, "A vintage water-cooled light machine gun fires "
        "a short hammering burst then stops abruptly with a hard "
        "metallic jam-click, dry outdoor field acoustics, no voices, "
        "no music, no other sounds."),
    "bugle_call": (4.0, "A solo military bugle plays a brisk confident "
        "advance call, bright and clear, open-air field acoustics, no "
        "voices, no other instruments."),
    "truck_crash": (4.0, "An old truck crashes through a taut wire farm "
        "fence: wooden post snap, twanging wire recoil, engine sputters "
        "to a stall, settling dust and rattle; no voices, no music."),
}

CUES = {
    "emu_epic_score": (95, "Sweeping sincere 1960s widescreen war-epic "
        "orchestral film score: a noble heroic brass fanfare theme over "
        "military snare drums and soaring strings, grand, earnest and "
        "adventurous, building to a triumphant fanfare finale. "
        "Instrumental only, no vocals, no choir."),
}


def copy_vo():
    VO5.mkdir(exist_ok=True)
    for dst, src in VO_COPIES.items():
        if (VO5 / dst).exists():
            print(f"skip vo {dst}")
            continue
        shutil.copy(HERE / src, VO5 / dst)
        print(f"copy vo {dst}")


def gen_img(job):
    name, aspect, prompt, refs = job
    out = FRAMES / f"{name}.png"
    if out.exists():
        return f"skip {name}"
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
            return f"OK   {name}"
        err = (res.stdout + res.stderr).strip()[-300:]
        print(f"retry {name} ({attempt}): {err}", flush=True)
    return f"FAIL {name}"


def gen_sfx(name, dur, prompt):
    out = SFX / f"{name}.mp3"
    if out.exists():
        return f"skip {name}"
    req = urllib.request.Request(
        "https://api.elevenlabs.io/v1/sound-generation",
        data=json.dumps({"text": prompt, "duration_seconds": dur,
                         "prompt_influence": 0.5}).encode(),
        headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        out.write_bytes(r.read())
    return f"OK   {name}"


def gen_music(name, dur, prompt):
    out = MUS / f"{name}.m4a"
    if out.exists():
        return f"skip {name}"
    r = subprocess.run(
        ["higgsfield", "generate", "create", "sonilo_music",
         "--prompt", prompt, "--duration", str(dur), "--wait",
         "--wait-timeout", "15m"],
        capture_output=True, text=True)
    urls = re.findall(r"https://\S+", r.stdout + r.stderr)
    if not urls:
        return f"FAIL {name}: {(r.stderr or r.stdout)[-200:]}"
    raw = MUS / f"{name}_raw"
    subprocess.run(["curl", "-sL", "-o", str(raw), urls[-1]], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw),
                    "-vn", "-c:a", "aac", "-b:a", "192k", str(out)],
                   check=True)
    raw.unlink()
    return f"OK   {name}"


if __name__ == "__main__":
    copy_vo()
    jobs = []
    with ThreadPoolExecutor(max_workers=5) as pool:
        jobs += [pool.submit(gen_img, j) for j in e5.NEW_FRAMES]
        jobs += [pool.submit(gen_sfx, n, d, p)
                 for n, (d, p) in SOUNDS.items()]
        jobs += [pool.submit(gen_music, n, d, p)
                 for n, (d, p) in CUES.items()]
        for f in jobs:
            print(f.result(), flush=True)
