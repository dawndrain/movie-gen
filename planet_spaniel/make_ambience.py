#!/usr/bin/env python3
"""Ambience beds (ElevenLabs sound-gen -> EQ -> stitch -> loudnorm).
Adapted from goddess/make_ambience.py, plus the raw-LUFS guard (a bed
needing >12 dB of gain is a failed generation — regenerate, don't boost)."""
import json
import math
import re
import subprocess
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
AMB = HERE / "ambience"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

BEDS = {
    "orchard": (
        "English orchard at dawn: gentle breeze through blossoming apple "
        "trees, sparse distant soft songbirds, calm spring air. Steady "
        "seamless loop, no sudden events, no voices, no crickets, no "
        "music, no dogs barking."),
    "sky": (
        "High open sky in flight: steady smooth rushing wind aloft, airy "
        "and vast, soft buffeting air stream. Steady seamless loop, no "
        "sudden events, no voices, no birds, no music, no engine."),
    "village": (
        "English village market square, daytime: soft crowd murmur "
        "without words, distant footsteps on cobblestones, gentle "
        "open-air tone. Steady seamless loop, no sudden events, no "
        "intelligible voices, no music, no dogs barking, no bells."),
    "storm": (
        "Mountain storm aloft: driving rain, strong gusting wind, low "
        "rolling distant thunder rumble, cold and wild. Steady seamless "
        "loop, no sudden loud cracks, no voices, no music."),
    "snow": (
        "High snowbound alpine valley: soft cold steady wind over snow, "
        "faint icy shimmer, hushed and vast. Steady seamless loop, no "
        "sudden events, no voices, no music, no birds."),
    "spring": (
        "Natural geothermal hot spring in snow: gentle steady bubbling "
        "water, soft steam hiss, light cold breeze above. Steady "
        "seamless loop, no sudden events, no voices, no music, no "
        "birds."),
}

TARGET_LEN = 300.0
SRC_LEN = 22.0
XFADE = 2.0


def lufs_of(p: Path) -> float:
    r = subprocess.run(["ffmpeg", "-i", str(p), "-af", "ebur128",
                        "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"I:\s*(-?[\d.]+)\s*LUFS", r.stderr)
    return float(m[-1]) if m else float("-inf")


def gen_bed(name: str, prompt: str) -> Path:
    raw = AMB / f"{name}_raw.mp3"
    for attempt in (1, 2):
        if not raw.exists():
            req = urllib.request.Request(
                "https://api.elevenlabs.io/v1/sound-generation",
                data=json.dumps({"text": prompt, "duration_seconds": SRC_LEN,
                                 "prompt_influence": 0.4}).encode(),
                headers={"xi-api-key": KEY, "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=300) as r:
                raw.write_bytes(r.read())
            print(f"gen  {raw.name}")
        lufs = lufs_of(raw)
        if lufs > -42.0:
            return raw
        print(f"DEAD bed {name} ({lufs:.1f} LUFS raw) — regenerating")
        raw.unlink()
    raise RuntimeError(f"bed {name} dead twice — rewrite the prompt")


def process(name: str) -> None:
    out = AMB / f"{name}_loop.m4a"
    if out.exists():
        print(f"skip {out.name}")
        return
    raw = gen_bed(name, BEDS[name])
    eq = AMB / f"{name}_eq.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw),
                    "-af", "highpass=f=100,lowpass=f=7000", str(eq)],
                   check=True)
    n = math.ceil((TARGET_LEN - XFADE) / (SRC_LEN - XFADE)) + 1
    inputs, fc = [], []
    for i in range(n):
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
                    "-map", "[fin]", "-c:a", "aac", "-b:a", "160k",
                    str(out)], check=True)
    eq.unlink(missing_ok=True)
    print(f"OK   {out.name}")


if __name__ == "__main__":
    AMB.mkdir(exist_ok=True)
    for name in BEDS:
        process(name)
