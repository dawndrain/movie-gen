#!/usr/bin/env python3
"""Narrator casting. Voice design previews + premade-fallback auditions
(the account sits at the 30-voice-slot cap — rabbit_hole recipe).

Usage: python3 make_voices.py design      # 2 briefs x 3 previews
       python3 make_voices.py premades    # TTS audition line thru premades
       python3 make_voices.py save NAME IDX  # adopt a preview (needs a slot)
       python3 make_voices.py page        # auditions.html for the director
"""
import base64
import html
import json
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec

HERE = Path(__file__).parent
AUD = HERE / "auditions"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

# every adjective is taken literally; no "breathy" (airy-lilt trap),
# age-neutral-safe wording. Two round-1 briefs, audition all previews.
DESCRIPTIONS = {
    "narr_hushed": (
        "An elderly English gentleman naturalist's voice, hushed and "
        "intimate with quiet wonder, warm precise received pronunciation, "
        "measured unhurried pacing, light aged texture. Professional "
        "wildlife documentary voiceover, clean close-mic studio recording, "
        "no background noise."),
    "narr_warm": (
        "A warm aged male English voice in a low-mid register, quietly "
        "delighted, crisp received pronunciation, gentle swells of "
        "emphasis like a wildlife film narrator, natural flowing prosody. "
        "Professional audiobook recording, clean close-mic, no background "
        "noise."),
}

SAMPLE = spec.AUDITION_LINE["narr"]

# fallback candidates if no voice slot frees up: premades with the right
# register (from the account's voice list, 2026-07-27)
PREMADES = {
    "george": "JBFqnCBsd6RMkjVDRZzb",   # warm captivating storyteller
    "bill": "pqHfZKP75CvOlQylNhV4",     # wise, mature, balanced
    "daniel": "onwK4e9ZLuTAKqWW03F9",   # steady broadcaster
    "brian": "nPczCjzI2devNBz1zQrb",    # deep, resonant, comforting
}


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
    if (AUD / "preview_ids.json").exists():
        ids = json.loads((AUD / "preview_ids.json").read_text())
    for char, desc in DESCRIPTIONS.items():
        if any(AUD.glob(f"design_{char}_*.mp3")):
            print(f"skip {char}")
            continue
        res = api("text-to-voice/create-previews",
                  {"voice_description": desc, "text": SAMPLE})
        for i, p in enumerate(res["previews"]):
            (AUD / f"design_{char}_{i}.mp3").write_bytes(
                base64.b64decode(p["audio_base_64"]))
            ids[f"{char}_{i}"] = p["generated_voice_id"]
        print(f"OK   {char}: {len(res['previews'])} previews")
    (AUD / "preview_ids.json").write_text(json.dumps(ids, indent=1))


def premades():
    AUD.mkdir(exist_ok=True)
    for name, vid in PREMADES.items():
        out = AUD / f"premade_{name}.mp3"
        if out.exists():
            print(f"skip {name}")
            continue
        req = urllib.request.Request(
            f"https://api.elevenlabs.io/v1/text-to-speech/{vid}",
            data=json.dumps({"text": SAMPLE,
                             "model_id": "eleven_multilingual_v2"}).encode(),
            headers={"xi-api-key": KEY, "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            out.write_bytes(r.read())
        print(f"OK   {name}")


def save(char: str, idx: str):
    ids = json.loads((AUD / "preview_ids.json").read_text())
    res = api("text-to-voice/create-voice-from-preview", {
        "voice_name": f"spaniel_{char}",
        "voice_description": DESCRIPTIONS[char],
        "generated_voice_id": ids[f"{char}_{idx}"]})
    print(f"{char} -> {res['voice_id']}")


def page():
    rows = []
    for p in sorted(AUD.glob("*.mp3")):
        rows.append(f'<div class="c"><b>{html.escape(p.stem)}</b>'
                    f'<audio controls preload="none" src="auditions/{p.name}">'
                    f'</audio></div>')
    (HERE / "auditions.html").write_text(
        '<!doctype html><meta charset="utf-8"><title>Planet Spaniel — '
        'narrator auditions</title><style>body{background:#141417;'
        'color:#e8e8ea;font:15px/1.6 -apple-system,sans-serif;max-width:'
        '760px;margin:24px auto}.c{display:flex;align-items:center;gap:14px;'
        'padding:10px;background:#1d1d22;border-radius:8px;margin:8px 0}'
        '.c b{width:200px}</style><h1>Planet Spaniel — narrator auditions'
        f'</h1><p>Audition line: {html.escape(SAMPLE)}</p>{"".join(rows)}')
    print("wrote auditions.html")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "design":
        design()
    elif cmd == "premades":
        premades()
    elif cmd == "save":
        save(sys.argv[2], sys.argv[3])
    elif cmd == "page":
        page()
