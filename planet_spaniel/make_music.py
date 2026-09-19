#!/usr/bin/env python3
"""Sonilo scratch cues for the animatic. Skips existing; re-run = retry."""
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
MUS = HERE / "music"

CUES = {
    "dawn": (60, "Gentle pastoral orchestral documentary underscore: soft "
        "strings, solo oboe and flute, tender and full of quiet wonder, "
        "early morning light, background film score heard as if from "
        "across a room. Instrumental only, no vocals."),
    "flight": (60, "Soaring joyful orchestral flight theme: strings and "
        "French horns lifting and swelling, exhilarating, warm, sweeping "
        "nature-documentary film score. Instrumental only, no vocals."),
    "migration": (75, "Grand epic orchestral journey theme: noble brass, "
        "purposeful driving strings, vast horizons, sweeping nature "
        "documentary film score. Instrumental only, no vocals."),
    "winter": (75, "Hushed tender winter underscore: quiet strings, "
        "celesta and soft piano over a low warm drone, cold air and "
        "warmth huddled against it, background film score. Instrumental "
        "only, no vocals."),
    "hunt": (60, "Tense stalking orchestral underscore building to a "
        "driving chase: creeping pizzicato strings and low woodwinds, "
        "then urgent racing strings and bold brass bursts, nature "
        "documentary hunt scene film score. Purely instrumental, "
        "absolutely no vocals, no choir, no humming."),
    "home": (90, "Warm swelling orchestral homecoming finale: strings and "
        "horns blooming with quiet joy and nostalgia, golden sunset glow, "
        "nature-documentary end-titles film score. Instrumental only, no "
        "vocals."),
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
