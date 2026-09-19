#!/usr/bin/env python3
"""Sonilo scratch cues for the animatic. Skips existing; re-run = retry."""
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
MUS = HERE / "music"

CUES = {
    "caper": (75, "Sly playful heist-caper cue: pizzicato strings, jazzy "
        "walking upright bass, brushed drums, sneaky muted trumpet stabs, "
        "light-fingered and mischievous, classic British crime-comedy film "
        "score. Instrumental only, no vocals."),
    "villain": (60, "Cold menacing spy-thriller villain cue: low sustained "
        "cello drone, sparse icy piano notes, tense strings, restrained and "
        "elegant menace, Bond-villain lair underscore heard as if from "
        "across a room. Instrumental only, no vocals."),
    "domestic": (75, "Warm bright domestic montage cue: cheerful acoustic "
        "guitar, glockenspiel, handclaps and light strings, cosy and "
        "wholesome, feel-good family-comedy montage film score. "
        "Instrumental only, no vocals."),
    "casing": (75, "Breezy jazzy casing-the-joint montage cue: swung "
        "vibraphone, finger snaps, cool walking bass, wry trumpet, sunny "
        "sixties heist-movie lounge score. Instrumental only, no vocals."),
    "missing": (75, "Tender melancholy cue: solo felt piano over soft "
        "strings, wistful and quiet, an ache of homesickness, understated "
        "film underscore heard as if from across a room. Instrumental "
        "only, no vocals."),
    "reunion": (75, "Warm swelling emotional reunion cue: strings blooming "
        "from quiet piano into a full tender crescendo of joy and release, "
        "sincere family-film score. Instrumental only, no vocals."),
    "end": (90, "Warm playful end-titles cue: the sly pizzicato heist "
        "groove now relaxed and happy, jazzy brushed drums, whistling "
        "melody feel, contented British crime-comedy end credits. "
        "Instrumental only, no vocals."),
}


def gen(name: str, dur: int, prompt: str) -> str:
    out = MUS / f"mus_{name}.m4a"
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
    raw = MUS / f"mus_{name}_raw"
    subprocess.run(["curl", "-sL", "-o", str(raw), urls[-1]], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw),
                    "-vn", "-c:a", "aac", "-b:a", "192k", str(out)],
                   check=True)
    raw.unlink()
    return f"OK   {name}"


if __name__ == "__main__":
    MUS.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        for res in pool.map(lambda kv: gen(kv[0], *kv[1]), CUES.items()):
            print(res, flush=True)
