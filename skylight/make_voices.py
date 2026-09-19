#!/usr/bin/env python3
"""SKYLIGHT casting via ElevenLabs voice design (playbook: prompt, don't
browse). Previews per role -> auditions.html for the director; a
provisional adoption gets the animatic TTS'd (re-TTS is cheap on recast).

Usage: python3 make_voices.py design         # 3 previews per brief
       python3 make_voices.py page           # auditions.html
       python3 make_voices.py save BRIEF IDX # adopt one preview
       python3 make_voices.py stats          # pitch/tempo per preview
"""
import base64
import html
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec

HERE = Path(__file__).parent
AUD = HERE / "auditions"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

# Briefs: RESTING state only (affect words become the permanent state).
# Emphasis comes from the script's own capitalization. All American —
# the compound is accent-neutral institutional, the city is American.
DESCRIPTIONS = {
    # G is female (2026-08-05 director call) and the voice carries the
    # film: charisma-first briefs — warmth and life as the RESTING state
    "gf_bright": (
        "A warm bright young adult female voice with a natural smiling "
        "quality, plain modern American accent, lively conversational "
        "pacing with musical pitch movement, open delighted resting "
        "tone, sounds like someone sharing good news. Clean close-mic "
        "studio recording, no background noise."),
    "gf_sunlit": (
        "A light expressive young adult female voice, modern American "
        "accent, quick animated pacing that leans into words with "
        "genuine relish, curious enthusiastic resting tone, frequent "
        "natural rises of astonishment. Clean close-mic studio "
        "recording, no background noise."),
    "gf_husky": (
        "A warm mid-register young adult female voice with a soft "
        "husky edge, modern American accent, easy expressive pacing, "
        "friendly wonder-struck resting tone, a ready laugh close "
        "under the surface. Clean close-mic studio recording, no "
        "background noise."),
    "ray_easy": (
        "A young adult male voice, low warm and relaxed, modern "
        "American accent, quick casual pacing, dry amused resting "
        "tone with an easy grin in it. Clean close-mic studio "
        "recording, no background noise."),
    "m201_level": (
        "A mature female voice, low steady measured register, precise "
        "neutral American diction, calm even administrative delivery, "
        "quiet unforced authority. Clean close-mic studio recording, no "
        "background noise."),
    "oper_gentle": (
        "A middle-aged male voice, soft mid-low register, mild friendly "
        "American accent, unhurried easygoing bedside delivery. Clean "
        "close-mic studio recording, no background noise."),
    "h22_flat": (
        "A deep male voice, flat matter-of-fact American delivery, "
        "slow-ish plain workmanlike pacing. Clean close-mic studio "
        "recording, no background noise."),
    "g07_thin": (
        "A reedy higher-pitched mature female voice, brisk clipped "
        "American delivery, mildly argumentative resting tone. Clean "
        "close-mic studio recording, no background noise."),
}
ROLE_OF_BRIEF = {"gf_bright": "g", "gf_sunlit": "g", "gf_husky": "g",
                 "ray_easy": "ray", "m201_level": "m201",
                 "oper_gentle": "oper", "h22_flat": "h22",
                 "g07_thin": "g07"}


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
                  {"voice_description": desc,
                   "text": spec.AUDITION_LINE[ROLE_OF_BRIEF[brief]]})
        for i, p in enumerate(res["previews"]):
            (AUD / f"design_{brief}_{i}.mp3").write_bytes(
                base64.b64decode(p["audio_base_64"]))
            ids[f"{brief}_{i}"] = p["generated_voice_id"]
        # write incrementally: a later brief's crash must not lose these ids
        (AUD / "preview_ids.json").write_text(json.dumps(ids, indent=1))
        print(f"OK   {brief}: {len(res['previews'])} previews", flush=True)


def save(brief: str, idx: str):
    ids = json.loads((AUD / "preview_ids.json").read_text())
    res = api("text-to-voice/create-voice-from-preview", {
        "voice_name": f"skylight_{brief}",
        "voice_description": DESCRIPTIONS[brief],
        "generated_voice_id": ids[f"{brief}_{idx}"]})
    print(f"{brief} -> {res['voice_id']}")
    return res["voice_id"]


def stats():
    pc = HERE.parent / "tools" / "pitch_check.py"
    for p in sorted(AUD.glob("design_*.mp3")):
        res = subprocess.run([sys.executable, str(pc), str(p)],
                             capture_output=True, text=True)
        line = (res.stdout or res.stderr).strip().splitlines()
        print(f"{p.stem}: {line[-1] if line else '?'}")


def page():
    secs = []
    for brief in DESCRIPTIONS:
        role = ROLE_OF_BRIEF[brief]
        rows = []
        for p in sorted(AUD.glob(f"design_{brief}_*.mp3")):
            rows.append(f'<div class="c"><b>{html.escape(p.stem)}</b>'
                        f'<audio controls preload="none" '
                        f'src="auditions/{p.name}"></audio></div>')
        secs.append(f"<h2>{role.upper()} <small>({brief})</small></h2>"
                    f"<p class='line'>{html.escape(spec.AUDITION_LINE[role])}"
                    f"</p>" + "".join(rows))
    (HERE / "auditions.html").write_text(
        '<!doctype html><meta charset="utf-8"><title>SKYLIGHT — voice '
        'auditions</title><style>body{background:#141417;color:#e8e8ea;'
        'font:15px/1.6 -apple-system,sans-serif;max-width:760px;margin:'
        '24px auto}h2{color:#7ac;margin:26px 0 4px}h2 small{color:#667;'
        'font-size:12px}.line{color:#99a;font-size:13px;margin:0 0 10px}'
        '.c{display:flex;align-items:center;gap:14px;padding:10px;'
        'background:#1d1d22;border-radius:8px;margin:8px 0}.c b{width:'
        '260px}</style><h1>SKYLIGHT — voice auditions</h1><p>Designed '
        'previews, three per role. Provisional picks are marked in '
        'spec.py CAST; to recast: <code>make_voices.py save BRIEF IDX'
        '</code>, swap the id in spec.CAST, re-run the animatic TTS '
        '(cheap).</p>' + "".join(secs))
    print("wrote auditions.html")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "design":
        design()
    elif cmd == "save":
        save(sys.argv[2], sys.argv[3])
    elif cmd == "stats":
        stats()
    elif cmd == "page":
        page()
