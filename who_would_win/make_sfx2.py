#!/usr/bin/env python3
"""One-shot SFX for slate v2 (ElevenLabs sound-generation). Skips existing."""
import json
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
SFX = HERE / "sfx"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

SOUNDS = {
    "elephant_trumpet": (4.0, "A single alarmed elephant trumpet blast, "
        "loud and panicked, rising in pitch, close-mic outdoor recording, "
        "no music, no other animals."),
    "orca_whistle": (3.0, "A single plaintive orca whistle call, a long "
        "descending squeaky killer-whale vocalization heard just above "
        "the water surface, no music, no other sounds."),
}

for name, (dur, prompt) in SOUNDS.items():
    out = SFX / f"{name}.mp3"
    if out.exists():
        print(f"skip {name}")
        continue
    req = urllib.request.Request(
        "https://api.elevenlabs.io/v1/sound-generation",
        data=json.dumps({"text": prompt, "duration_seconds": dur,
                         "prompt_influence": 0.5}).encode(),
        headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        out.write_bytes(r.read())
    print(f"OK   {name}")
