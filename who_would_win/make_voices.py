#!/usr/bin/env python3
"""Cast the series ANNOUNCER via ElevenLabs voice design.

Usage: python3 make_voices.py design      # previews per brief (skips existing)
       python3 make_voices.py page        # auditions.html for the director
       python3 make_voices.py adopt BRIEF IDX   # create voice, print id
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

# Briefs target acoustically extreme registers (deep bass escapes the
# attractor pool at ~48% vs 23% in the modal band — playbook, Voices).
DESCRIPTIONS = {
    "trailer_bass": (
        "An extremely deep booming bass male American voice, classic "
        "movie-trailer and monster-truck-rally announcer, huge chest "
        "resonance, gravelly edge, big dramatic projection at all times. "
        "Clean close-mic studio recording, no background noise."),
    "fight_gravel": (
        "A gravelly powerful male American ring announcer voice, low and "
        "rough with a torn raspy texture, punchy hyped delivery, sharp "
        "consonants. Clean close-mic studio recording, no background "
        "noise."),
    "posh_doc": (
        "A refined aged British male natural-history narrator voice, dry "
        "and precise with airy head resonance, hushed intimate close-mic "
        "delivery over a fragile papery texture. Clean close-mic studio "
        "recording, no background noise."),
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
    for brief, desc in DESCRIPTIONS.items():
        if any(AUD.glob(f"design_{brief}_*.mp3")):
            print(f"skip {brief}")
            continue
        res = api("text-to-voice/create-previews",
                  {"voice_description": desc, "text": spec.AUDITION_LINE})
        for i, p in enumerate(res["previews"]):
            (AUD / f"design_{brief}_{i}.mp3").write_bytes(
                base64.b64decode(p["audio_base_64"]))
            ids[f"{brief}_{i}"] = p["generated_voice_id"]
        print(f"OK   {brief}: {len(res['previews'])} previews", flush=True)
    (AUD / "preview_ids.json").write_text(json.dumps(ids, indent=1))


def adopt(brief: str, idx: str):
    ids = json.loads((AUD / "preview_ids.json").read_text())
    res = api("text-to-voice/create-voice-from-preview", {
        "voice_name": f"www_announcer_{brief}_{idx}",
        "voice_description": DESCRIPTIONS[brief],
        "generated_voice_id": ids[f"{brief}_{idx}"]})
    print(f"announcer -> {res['voice_id']}  (set spec.CAST['ann'])")


def page():
    rows = []
    for p in sorted(AUD.glob("design_*.mp3")):
        b64 = base64.b64encode(p.read_bytes()).decode()
        rows.append(
            f"<div class=c><b>{html.escape(p.stem)}</b><br>"
            f"<audio controls src='data:audio/mp3;base64,{b64}'></audio></div>")
    (HERE / "auditions.html").write_text(
        "<meta charset=utf-8><title>WWW announcer auditions</title>"
        "<style>body{font-family:sans-serif;background:#111;color:#eee;"
        "max-width:700px;margin:2em auto}.c{margin:1em 0;padding:1em;"
        "background:#1c1c1c;border-radius:8px}</style>"
        f"<h1>WHO WOULD WIN? — announcer auditions</h1>"
        f"<p>Line: {html.escape(spec.AUDITION_LINE)}</p>" + "".join(rows))
    print("auditions.html written")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "design":
        design()
    elif cmd == "page":
        page()
    elif cmd == "adopt":
        adopt(sys.argv[2], sys.argv[3])
