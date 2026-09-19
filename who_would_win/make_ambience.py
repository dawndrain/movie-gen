#!/usr/bin/env python3
# Ambience beds (adapted from tools/templates/make_ambience.py).
"""22s texture -> EQ -> crossfade-stitch to 60s -> loudnorm -30 LUFS.
Usage: python3 make_ambience.py    (skips existing; re-run = retry)"""
import json
import math
import subprocess
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
AMB = HERE / "ambience"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

BEDS = {
    "jungle": (
        "Dense tropical rainforest daytime bed: layered exotic birdsong, "
        "constant insect buzz, leaves rustling in a light breeze. Steady "
        "seamless loop, no sudden events, no voices, no monkeys screaming, "
        "no music, no rain."),
    "stadium": (
        "Outdoor athletics stadium bed: a low continuous murmur of a "
        "medium-sized excited crowd in open air, light wind over grass, "
        "distant flag flutter. Steady seamless loop, no applause bursts, "
        "no whistles, no intelligible words, no announcer, no music."),
    "ice": (
        "Arctic pack ice bed: steady cold wind over open ice, faint "
        "distant ice creaks, occasional far-off seabird. Steady "
        "seamless loop, no sudden events, no voices, no music, no "
        "footsteps."),
    "arena": (
        "Indoor boxing arena bed: low continuous murmur of a fight "
        "crowd under a high roof, occasional distant seat creak, big "
        "room reverb. Steady seamless loop, no applause bursts, no "
        "bell, no intelligible words, no announcer, no music."),
}

TARGET_LEN = 60.0
SRC_LEN = 22.0
XFADE = 2.0


def process(name: str) -> None:
    out = AMB / f"{name}_loop.m4a"
    if out.exists():
        print(f"skip {out.name}")
        return
    raw = AMB / f"{name}_raw.mp3"
    if not raw.exists():
        req = urllib.request.Request(
            "https://api.elevenlabs.io/v1/sound-generation",
            data=json.dumps({"text": BEDS[name], "duration_seconds": SRC_LEN,
                             "prompt_influence": 0.4}).encode(),
            headers={"xi-api-key": KEY, "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=300) as r:
            raw.write_bytes(r.read())
        print(f"gen  {raw.name}")
    eq = AMB / f"{name}_eq.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw),
                    "-af", "highpass=f=100,lowpass=f=7000", str(eq)], check=True)
    n = math.ceil((TARGET_LEN - XFADE) / (SRC_LEN - XFADE)) + 1
    inputs, fc = [], []
    for _ in range(n):
        inputs += ["-i", str(eq)]
    cur = "[0:a]"
    for i in range(1, n):
        lab = f"[x{i}]" if i < n - 1 else "[out]"
        fc.append(f"{cur}[{i}:a]acrossfade=d={XFADE}:c1=tri:c2=tri{lab}")
        cur = lab
    fc.append(f"[out]atrim=duration={TARGET_LEN},"
              f"loudnorm=I=-30:TP=-3:LRA=7[fin]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs,
                    "-filter_complex", ";".join(fc),
                    "-map", "[fin]", "-c:a", "aac", "-b:a", "160k", str(out)],
                   check=True)
    eq.unlink(missing_ok=True)
    print(f"OK   {out.name}")


if __name__ == "__main__":
    AMB.mkdir(exist_ok=True)
    for name in BEDS:
        process(name)
