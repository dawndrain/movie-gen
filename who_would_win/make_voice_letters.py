#!/usr/bin/env python3
"""Design the Ken Burns LETTER READER voice (aged dry Australian) via
ElevenLabs voice design. Generates 3 previews, pitch-screens them, and
adopts the best candidate automatically (provisional — Dawn casts by
ear; auditions land in auditions/ for her review).

Usage: python3 make_voice_letters.py design   # previews
       python3 make_voice_letters.py adopt N  # create voice from preview N
"""
import base64
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
AUD = HERE / "auditions"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

BRIEF = (
    "A very old weathered Australian man in his eighties reading a "
    "wartime letter aloud, dry thin papery voice, slow deliberate "
    "measured pace, weary and dignified, strong broad Australian "
    "accent. Clean close-mic studio recording, no background noise.")
LINE = ("Dearest Margaret. Tomorrow we deploy against the emu. Two "
        "Lewis guns, ten thousand rounds of ammunition. The Major "
        "expects the business settled inside the week.")


def api(path: str, payload: dict) -> dict:
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/{path}",
        data=json.dumps(payload).encode(),
        headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())


def design():
    AUD.mkdir(exist_ok=True)
    ids = {}
    f = AUD / "letters_preview_ids.json"
    if f.exists():
        ids = json.loads(f.read_text())
    if not any(AUD.glob("design_letters_*.mp3")):
        res = api("text-to-voice/create-previews",
                  {"voice_description": BRIEF, "text": LINE})
        for i, p in enumerate(res["previews"]):
            (AUD / f"design_letters_{i}.mp3").write_bytes(
                base64.b64decode(p["audio_base_64"]))
            ids[str(i)] = p["generated_voice_id"]
        f.write_text(json.dumps(ids, indent=1))
    for p in sorted(AUD.glob("design_letters_*.mp3")):
        r = subprocess.run(
            [sys.executable, str(HERE.parent / "tools" / "pitch_check.py"),
             str(p)], capture_output=True, text=True)
        print(p.name, (r.stdout or r.stderr).strip()[:120])


def adopt(idx: str):
    ids = json.loads((AUD / "letters_preview_ids.json").read_text())
    res = api("text-to-voice/create-voice-from-preview", {
        "voice_name": f"www_letters_aged_aus_{idx}",
        "voice_description": BRIEF,
        "generated_voice_id": ids[idx]})
    print(res["voice_id"])


if __name__ == "__main__":
    if sys.argv[1] == "design":
        design()
    else:
        adopt(sys.argv[2])
