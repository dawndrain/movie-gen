#!/usr/bin/env python3
"""Walmart gameshow HOST voice: design previews, pitch-check, adopt, TTS
the two in-clip host lines (used as --audio refs; Seedance performs them).
PROVISIONAL cast — Dawn casts by ear; recast = re-TTS + re-roll 2 clips.

Usage: python3 make_host_voice.py design | adopt IDX | tts VOICE_ID
"""
import base64
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
AUD = HERE / "auditions"
VO = HERE / "vo_gs"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

# The slot-1 male attractor IS the retro-announcer archetype (playbook,
# Voices) — for once the rep company is the right casting.
DESC = ("A classic American television game show host, warm smooth "
        "medium-deep announcer voice, polished upbeat broadcast "
        "delivery, professional charm, crisp diction. Clean close-mic "
        "studio recording, no background noise.")
LINE = ("One hundred dollars. Any items in this store. And at three "
        "o'clock — a Roman legionary.")

# design text must clear ElevenLabs' 100-char minimum; TTS lines above
# stay as scripted.
DESIGN_LINE = ("Welcome back to the show, everybody! One hundred "
               "dollars. Any items in this store. And at three o'clock, "
               "in the parking lot outside — a fully armed Roman "
               "legionary. Let's see what he does with it.")

LINES = {
    "host_open": LINE,
    "host_ringside": ("He's gone with the spray. The machete stays "
                      "in the cart."),
}


def api(path, payload):
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/{path}",
        data=json.dumps(payload).encode(),
        headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())


cmd = sys.argv[1]
if cmd == "design":
    AUD.mkdir(exist_ok=True)
    res = api("text-to-voice/create-previews",
              {"voice_description": DESC, "text": DESIGN_LINE})
    ids = {}
    idsf = AUD / "preview_ids.json"
    if idsf.exists():
        ids = json.loads(idsf.read_text())
    for i, p in enumerate(res["previews"]):
        f = AUD / f"design_gameshow_host_{i}.mp3"
        f.write_bytes(base64.b64decode(p["audio_base_64"]))
        ids[f"gameshow_host_{i}"] = p["generated_voice_id"]
        print(f"OK   preview {i}")
    idsf.write_text(json.dumps(ids, indent=1))
    for i in range(len(res["previews"])):
        subprocess.run([sys.executable, str(HERE.parent / "tools" / "pitch_check.py"),
                        str(AUD / f"design_gameshow_host_{i}.mp3")])
elif cmd == "adopt":
    ids = json.loads((AUD / "preview_ids.json").read_text())
    res = api("text-to-voice/create-voice-from-preview", {
        "voice_name": f"www_gameshow_host_{sys.argv[2]}",
        "voice_description": DESC,
        "generated_voice_id": ids[f"gameshow_host_{sys.argv[2]}"]})
    print(res["voice_id"])
elif cmd == "tts":
    VO.mkdir(exist_ok=True)
    for name, text in LINES.items():
        out = VO / f"{name}.mp3"
        if out.exists():
            print(f"skip {name}")
            continue
        req = urllib.request.Request(
            f"https://api.elevenlabs.io/v1/text-to-speech/{sys.argv[2]}",
            data=json.dumps({"text": text,
                             "model_id": "eleven_multilingual_v2"}).encode(),
            headers={"xi-api-key": KEY, "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            out.write_bytes(r.read())
        print(f"OK   {name}")
