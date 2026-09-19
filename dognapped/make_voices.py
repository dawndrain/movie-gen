#!/usr/bin/env python3
"""DOGNAPPED casting. The account sits at the 30-voice-slot cap, so the
animatic casts from the existing roster (in-account professionals +
premades); voice-design previews are generated for the audition page so
the director can free a slot and adopt one later if a roster pick loses.

Usage: python3 make_voices.py roster     # TTS audition lines thru candidates
       python3 make_voices.py design     # design previews per role
       python3 make_voices.py save BRIEF IDX  # adopt a preview (needs a slot)
       python3 make_voices.py page       # auditions.html for the director
"""
import base64
import html
import json
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec

HERE = Path(__file__).parent
AUD = HERE / "auditions"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

# role -> {candidate_name: voice_id} from the account roster (2026-07-27)
CANDIDATES = {
    "moz": {
        "archie": "TOHdGJrknwd4eal0jqpE",
        "carter": "qNkzaJoHLLdpvgh5tISm",
        "cooper": "GsfuR3Wo2BACoxELWyEF",
        "wc_steve": "jr4BEb8zU7Zqyvq3fU4R",
        "callum": "N2lVS1w4EtoT3dr4eOWO",     # premade husky trickster
        "daniel": "onwK4e9ZLuTAKqWW03F9",     # premade British broadcaster
    },
    "brick": {
        "brian": "nPczCjzI2devNBz1zQrb",      # premade deep resonant comforting
        "deepray": "tHX3st5GOLcIi8WJRtqa",
        "branok": "Vs5CmVCVJwW4odQS2pVf",
        "john_north": "7rQX8r6PVq3gfJ8rZzyE",
    },
    "voss": {
        "henry": "VRAN0xryQGUWtDuwToRv",      # royal, elegant, precise diction
        "alistair": "UzI1NsMEV3ni5JRkRSls",
        "sterling": "jhBzyKbsdeM6F66SZCaK",
        "damien": "pHD4qotPFeOAuU1YsFjv",
    },
    "mrsf": {
        "charlotte": "rhS7yjXTU4uIlRxXhNW7",
        "nana_margaret": "xIzR6egd3S3LJZbVW0c1",
        "enid": "byQMr3answnWiGKk0ZUm",
        "lily": "pFZP5JQG7iQjIQuC4Bku",       # premade velvety British
        "alice": "Xb7hH8MSUJpSbSDYk0k2",      # premade British
    },
}

# voice-design briefs: RESTING state only (affect words become the
# permanent state — 2026-07-27 law); no "breathy"; age-neutral wording.
DESCRIPTIONS = {
    "moz_wiry": (
        "A fast light London tenor male voice, fast-talking working-class "
        "Cockney accent, quick natural conversational pacing, dry sardonic "
        "resting tone. Clean close-mic studio recording, no background "
        "noise."),
    "brick_soft": (
        "A very deep low bass male English voice with big warm chest "
        "resonance, unhurried plain matter-of-fact delivery, mild kind "
        "resting tone, working-class northern English accent. Clean "
        "close-mic studio recording, no background noise."),
    "voss_icy": (
        "A precise male English voice in a low-mid register, immaculate "
        "clipped received pronunciation, cold controlled even delivery, "
        "quiet aristocratic authority. Clean close-mic studio recording, "
        "no background noise."),
    "mrsf_posh": (
        "A mature female English voice, plummy warm received "
        "pronunciation, musical fluttering intonation, fond doting "
        "resting tone. Clean close-mic studio recording, no background "
        "noise."),
}
ROLE_OF_BRIEF = {"moz_wiry": "moz", "brick_soft": "brick",
                 "voss_icy": "voss", "mrsf_posh": "mrsf"}


def api(path: str, payload: dict) -> dict:
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/{path}",
        data=json.dumps(payload).encode(),
        headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())


def tts_to(out: Path, voice_id: str, text: str) -> Path:
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
        data=json.dumps({"text": text,
                         "model_id": "eleven_multilingual_v2"}).encode(),
        headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        out.write_bytes(r.read())
    return out


def roster():
    AUD.mkdir(exist_ok=True)
    jobs = []
    for role, cands in CANDIDATES.items():
        for name, vid in cands.items():
            out = AUD / f"{role}__{name}.mp3"
            if out.exists():
                print(f"skip {out.name}")
                continue
            jobs.append((out, vid, spec.AUDITION_LINE[role]))
    with ThreadPoolExecutor(max_workers=4) as pool:
        for out in pool.map(lambda j: tts_to(*j), jobs):
            print(f"OK   {out.name}", flush=True)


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
        print(f"OK   {brief}: {len(res['previews'])} previews", flush=True)
    (AUD / "preview_ids.json").write_text(json.dumps(ids, indent=1))


def save(brief: str, idx: str):
    ids = json.loads((AUD / "preview_ids.json").read_text())
    res = api("text-to-voice/create-voice-from-preview", {
        "voice_name": f"dognapped_{brief}",
        "voice_description": DESCRIPTIONS[brief],
        "generated_voice_id": ids[f"{brief}_{idx}"]})
    print(f"{brief} -> {res['voice_id']}")


def page():
    secs = []
    for role in CANDIDATES:
        brief = [b for b, r in ROLE_OF_BRIEF.items() if r == role][0]
        rows = []
        for p in (sorted(AUD.glob(f"{role}__*.mp3"))
                  + sorted(AUD.glob(f"design_{brief}_*.mp3"))):
            cand = p.stem.split("__")[-1]
            star = (" ★ current pick"
                    if CANDIDATES[role].get(cand) == spec.CAST.get(role)
                    else "")
            rows.append(f'<div class="c"><b>{html.escape(p.stem)}{star}</b>'
                        f'<audio controls preload="none" '
                        f'src="auditions/{p.name}"></audio></div>')
        secs.append(f"<h2>{role.upper()}</h2>"
                    f"<p class='line'>{html.escape(spec.AUDITION_LINE[role])}"
                    f"</p>" + "".join(rows))
    (HERE / "auditions.html").write_text(
        '<!doctype html><meta charset="utf-8"><title>DOGNAPPED — voice '
        'auditions</title><style>body{background:#141417;color:#e8e8ea;'
        'font:15px/1.6 -apple-system,sans-serif;max-width:760px;margin:'
        '24px auto}h2{color:#fc6;margin:26px 0 4px}.line{color:#99a;'
        'font-size:13px;margin:0 0 10px}.c{display:flex;align-items:center;'
        'gap:14px;padding:10px;background:#1d1d22;border-radius:8px;'
        'margin:8px 0}.c b{width:260px}</style><h1>DOGNAPPED — voice '
        'auditions</h1><p>Roster candidates (usable now, no slot needed) '
        'and designed previews (need a freed voice slot: '
        '<code>make_voices.py save BRIEF IDX</code>, then swap the id in '
        'spec.CAST and re-TTS — cheap).</p>' + "".join(secs))
    print("wrote auditions.html")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "roster":
        roster()
    elif cmd == "design":
        design()
    elif cmd == "save":
        save(sys.argv[2], sys.argv[3])
    elif cmd == "page":
        page()
