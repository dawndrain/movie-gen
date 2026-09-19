#!/usr/bin/env python3
"""Library (real-actor) voice auditions for the Antimemetics film.

Voice DESIGN draws from a ~6-voice attractor pool (playbook, 2026-08-24), so
this recasts every character from the ElevenLabs Voice Library instead —
professional clones of real people (GET /v1/shared-voices).

Per character:
  1. pool   — search the library by gender/age/accent/use-case
  2. screen — download each candidate's free preview; drop noisy/muffled
              recordings (quality()), measure median F0, keep those inside
              the character's target register
  3. pick   — N candidates spread across that register, no voice used twice
  4. read   — add voice to the account, TTS the character's audition line,
              then REMOVE it again (48 candidates > free slots; winners are
              re-added later from the owner/voice ids in library_cast.json)

Output: auditions_lib/<char>_<n>.mp3 + auditions_lib/library_cast.json
Usage:  python3 make_library_auditions.py [char ...]   (skips finished chars)
        python3 make_library_auditions.py --more <char> [per_brief]
            (appends round-2 candidates from the MORE briefs)
        python3 make_library_auditions.py --ids <char> <pool.json> <id>...
            (replaces a char's candidates with hand-picked pool voices)
Then:   python3 make_casting_page.py
"""
import json
import math
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np

from make_casting_page import median_f0
from make_voice_auditions import LINES

HERE = Path(__file__).parent
OUT = HERE / "auditions_lib"
PREV = OUT / "_previews"
CAST_JSON = OUT / "library_cast.json"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()
API = "https://api.elevenlabs.io/v1"
N_PICKS = 4
SCREEN_MAX = 45          # previews to download+measure per character
MIN_HF, MIN_SNR = -30.0, 38.0   # recording-quality floor (see quality())
# tags that mark a novelty/wellness voice rather than a screen actor
AVOID = ("gamer", "asmr", "meditation", "sassy", "cartoon", "kid", "anime",
         "hypnosis", "sleep", "santa", "robot", "sultry", "seductive")
ACTING = ("conversational", "characters_animation", "characters",
          "entertainment_tv", "social_media")

# char -> search filters, target median-F0 band (Hz), and keywords that
# earn a ranking bonus when found in the voice's name/description/tags.
SPECS = {
    "marion":  dict(gender="female", ages=["middle_aged", "old"], accent="american",
                    f0=(150, 198), want=["low", "deep", "calm", "serious", "dry",
                                         "authoritative", "mature", "confident"]),
    "adam":    dict(gender="male", ages=["middle_aged"], accent="british",
                    f0=(95, 135), want=["warm", "gentle", "educated", "rp",
                                        "soft", "wit", "calm"]),
    "kim":     dict(gender="male", ages=["young"], accent="american",
                    f0=(122, 165), want=["casual", "fast", "energetic", "young",
                                         "new york", "natural", "nerd"]),
    "hughes":  dict(gender="male", ages=["young", "middle_aged"], accent="american",
                    f0=(125, 170), want=["nerd", "quirky", "energetic", "bright",
                                         "nasal", "excited", "fast"]),
    "o5_8":    dict(gender="male", ages=["middle_aged", "old"], accent="american",
                    f0=(85, 118), want=["smooth", "executive", "authoritative",
                                        "polished", "resonant", "confident"]),
    "gauss":   dict(gender="male", ages=["middle_aged", "old"], accent="american",
                    f0=(75, 112), want=["gravel", "rough", "gruff", "raspy",
                                        "military", "tough", "rugged"]),
    "moreno":  dict(gender="female", ages=["young"], accent="american",
                    f0=(190, 255), want=["bright", "fast", "energetic", "casual",
                                         "natural", "upbeat", "quick"]),
    "barsin":  dict(gender="male", ages=["middle_aged", "old"], accent="american",
                    f0=(65, 102), want=["deep", "bass", "gentle", "kind", "calm",
                                        "warm", "soothing"]),
    "hostile": dict(gender="male", ages=["young", "middle_aged"], accent="american",
                    f0=(115, 175), want=["creepy", "villain", "raspy", "whisper",
                                         "sinister", "thin", "menacing", "cold"]),
    "ulrich":  dict(gender="female", ages=["middle_aged"], accent="american",
                    f0=(165, 225), want=["crisp", "clear", "professional",
                                         "confident", "warm", "direct"]),
    "marness": dict(gender="male", ages=["old"], accent="american",
                    f0=(75, 120), want=["deep", "wise", "grandfather", "storytell",
                                        "commanding", "gravel", "rich"]),
    "grey":    dict(gender="male", ages=["middle_aged"], accent="american",
                    f0=(100, 140), want=["smooth", "corporate", "friendly",
                                         "salesman", "pleasant", "professional",
                                         "announcer"]),
    # ---- small parts (round added 2026-09-19) -----------------------------
    "clay":    dict(gender="male", ages=["young"], accent="american",
                    f0=(120, 175), want=["young", "boyish", "earnest", "eager",
                                         "bright", "clean", "natural", "polite"]),
    "li":      dict(gender="male", ages=["middle_aged", "old"],
                    accent=["american", "chinese"], f0=(95, 140),
                    want=["chinese", "asian", "calm", "quiet", "soft",
                          "measured", "reserved", "precise", "professional"]),
    "marness_old": dict(gender="male", ages=["old"], accent="american",
                    f0=(75, 135), want=["elderly", "frail", "weathered", "aged",
                                        "grandfather", "raspy", "gravel",
                                        "grandpa", "very old"]),
    "sanchez": dict(gender="male", ages=["middle_aged"], accent="american",
                    f0=(95, 135), want=["cold", "military", "flat", "direct",
                                        "firm", "commander", "serious", "stern"]),
    "lujan":   dict(gender="male", ages=["middle_aged", "old"],
                    accent=["american", "spanish", "latin american"],
                    f0=(85, 125), want=["formal", "stern", "cultured", "deep",
                                        "gruff", "refined", "serious"]),
    "bochner": dict(gender="female", ages=["young", "middle_aged"],
                    accent="american", f0=(170, 230),
                    want=["flat", "clinical", "neutral", "calm", "monotone",
                          "professional", "matter", "deadpan"]),
}


# Second-round pulls (--more): when none of a character's first four landed,
# search again on a DIFFERENT brief rather than deeper into the same one.
# Each entry is a sub-search merged over the character's SPECS row.
MORE = {
    # round 1 was four smooth American executives and none stuck. He is the
    # strange one: try quiet/measured rather than polished, a hollowed older
    # read for the epilogue, and non-American registers.
    "o5_8": [
        dict(want=["calm", "measured", "quiet", "soft", "thoughtful", "gentle",
                   "precise", "intelligent", "dry", "subtle"], f0=(90, 135)),
        dict(ages=["old"], want=["weary", "wise", "soft", "quiet", "calm",
                                 "thoughtful", "gentle", "measured"], f0=(80, 130)),
        dict(accent="british", want=["calm", "measured", "refined", "dry",
                                     "precise", "quiet", "educated"], f0=(85, 130)),
        dict(accent="transatlantic", ages=["middle_aged", "old"],
             want=["calm", "measured", "refined", "formal", "precise"], f0=(85, 130)),
    ],
}


def quality(mp3):
    """(hf_db, snr_db) of a clip. A library clone reproduces its SOURCE
    recording: a noisy room (low SNR) or a muffled/band-limited mic (no
    energy above 6 kHz) comes through in every TTS line, and the actor's
    free preview shows it exactly as our read will (checked 2026-09-19)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-ac", "1",
                          "-ar", "44100", "-f", "f32le", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    n = 2048
    if len(x) < n * 8:
        return -99.0, 0.0
    fr = np.lib.stride_tricks.sliding_window_view(x, n)[::1024] * np.hanning(n)
    S = np.abs(np.fft.rfft(fr, axis=1)) ** 2
    f = np.fft.rfftfreq(n, 1 / 44100)
    e = S.sum(1)
    loud, quiet = e > np.percentile(e, 60), e < np.percentile(e, 8)
    P = S[loud].mean(0)
    hf = 10 * np.log10(P[(f > 6000) & (f < 12000)].sum()
                       / P[(f > 300) & (f < 3000)].sum())
    snr = 10 * np.log10(e[loud].mean() / max(e[quiet].mean(), 1e-12))
    return float(hf), float(snr)


TARGET_LUFS = -18.0


def lufs(mp3):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mp3), "-af",
                          "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return float(err.split("I:")[-1].split("LUFS")[0])


def level(mp3):
    """Gain every read to the same loudness. Library clones come back up to
    17 dB apart (Nik: -33.7 LUFS vs Jeff: -14.8), and a quiet read auditions
    as 'muffled' while a loud one auditions as 'better' — neither is the
    voice. Static gain + limiter, so the performance dynamics are untouched."""
    gain = TARGET_LUFS - lufs(mp3)
    if abs(gain) < 0.5:
        return
    tmp = mp3.with_suffix(".lvl.mp3")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-af",
                    f"volume={gain:.1f}dB,alimiter=limit=0.89", "-b:a", "192k",
                    str(tmp)], check=True)
    tmp.replace(mp3)


def clean(mp3):
    hf, snr = quality(mp3)
    return hf >= MIN_HF and snr >= MIN_SNR


def call(method, url, body=None, raw=False, timeout=180):
    headers = {"xi-api-key": KEY} if "elevenlabs.io" in url else {}
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                blob = r.read()
                return blob if raw else json.loads(blob or b"{}")
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code in (429, 500, 502, 503) and attempt < 3:
                time.sleep(4 * (attempt + 1))
                continue
            raise RuntimeError(f"{method} {url.split('?')[0]} -> {e.code} {msg}")
        except (urllib.error.URLError, TimeoutError):
            if attempt == 3:
                raise
            time.sleep(4 * (attempt + 1))


def pool(spec):
    seen = {}
    accents = spec["accent"] if isinstance(spec["accent"], list) else [spec["accent"]]
    for age in spec["ages"]:
        for accent in accents:
            for page in (0, 1):
                q = urllib.parse.urlencode(dict(
                    page_size=100, page=page, gender=spec["gender"], age=age,
                    accent=accent, language="en", category="professional"))
                d = call("GET", f"{API}/shared-voices?{q}")
                for v in d.get("voices", []):
                    seen[v["voice_id"]] = v
                if not d.get("has_more"):
                    break
    return list(seen.values())


def rank(v, spec):
    text = " ".join(str(v.get(k) or "") for k in
                    ("name", "description", "descriptive", "use_case")).lower()
    hits = sum(w in text for w in spec["want"])
    hits -= 3 * sum(w in text for w in AVOID if w not in spec["want"])
    acting = 1.5 if (v.get("use_case") or "") in ACTING else 0.0
    return hits + acting + 0.25 * math.log10(1 + (v.get("cloned_by_count") or 0))


def screen(char, spec, taken):
    PREV.mkdir(parents=True, exist_ok=True)
    cands = [v for v in pool(spec)
             if v["voice_id"] not in taken and v.get("preview_url")]
    cands.sort(key=lambda v: -rank(v, spec))
    out = []
    for v in cands[:SCREEN_MAX]:
        p = PREV / f"{v['voice_id']}.mp3"
        if not p.exists():
            try:
                p.write_bytes(call("GET", v["preview_url"], raw=True, timeout=60))
            except Exception as e:                      # dead preview: skip voice
                print(f"   preview failed {v['name'][:40]}: {e}")
                continue
        f0 = median_f0(p)
        if f0 and clean(p):
            out.append((v, f0))
    print(f"  {char}: pool {len(cands)}, clean+voiced {len(out)}")
    return out


def pick(screened, spec):
    lo, hi = spec["f0"]
    inband = [(v, f) for v, f in screened if lo <= f <= hi]
    if len(inband) < N_PICKS:                           # widen rather than starve
        mid = (lo + hi) / 2
        rest = sorted((x for x in screened if x not in inband),
                      key=lambda x: abs(x[1] - mid))
        inband += rest[:N_PICKS - len(inband)]
    # one pick per register slice, best-ranked voice within each slice
    inband.sort(key=lambda x: x[1])
    picks, n = [], len(inband)
    for i in range(N_PICKS):
        sl = inband[i * n // N_PICKS:(i + 1) * n // N_PICKS]
        if sl:
            picks.append(max(sl, key=lambda x: rank(x[0], spec)))
    return picks


def read(char, i, v, line):
    """add -> TTS -> remove. Returns the account-local voice id used."""
    mp3 = OUT / f"{char}_{i}.mp3"
    added = call("POST", f"{API}/voices/add/{v['public_owner_id']}/{v['voice_id']}",
                 {"new_name": f"AMD_{char}_{v['name'][:24]}"})
    vid = added["voice_id"]
    try:
        audio = call("POST", f"{API}/text-to-speech/{vid}",
                     {"text": line, "model_id": "eleven_multilingual_v2"}, raw=True)
        mp3.write_bytes(audio)
        level(mp3)
    finally:
        try:
            call("DELETE", f"{API}/voices/{vid}")
        except Exception as e:
            print(f"   WARNING could not remove {vid}: {e}")
    return mp3


def row(i, v, pf0, mp3, **extra):
    return dict(
        slot=i, name=v["name"], voice_id=v["voice_id"],
        public_owner_id=v["public_owner_id"], age=v.get("age"),
        accent=v.get("accent"), descriptive=v.get("descriptive"),
        use_case=v.get("use_case"), description=v.get("description"),
        cloned_by_count=v.get("cloned_by_count"),
        preview_f0=round(pf0), read_f0=round(median_f0(mp3)),
        read_dirty=not clean(mp3), **extra)


def more(char, per_brief, cast):
    """Append second-round candidates: the best `per_brief` clean in-band
    voices from each MORE[char] sub-search, skipping every voice (and every
    actor name) already auditioned for anyone."""
    line = LINES[char]
    taken = {c["voice_id"] for cs in cast.values() for c in cs}
    actors = {c["name"].split(" - ")[0].strip().lower()
              for cs in cast.values() for c in cs}
    rows = cast.setdefault(char, [])
    for n, brief in enumerate(MORE[char], 1):
        spec = {**SPECS[char], **brief}
        lo, hi = spec["f0"]
        got = 0
        for v, f0 in sorted(screen(f"{char} brief {n}", spec, taken),
                            key=lambda x: -rank(x[0], spec)):
            actor = v["name"].split(" - ")[0].strip().lower()
            if got >= per_brief or not lo <= f0 <= hi or actor in actors:
                continue
            i = max((r["slot"] for r in rows), default=0) + 1
            try:
                mp3 = read(char, i, v, line)
            except Exception as e:
                print(f"   {char}_{i} {v['name'][:40]} FAILED: {e}")
                continue
            rows.append(row(i, v, f0, mp3, round=2))
            taken.add(v["voice_id"])
            actors.add(actor)
            got += 1
            print(f"   {char}_{i}: {v['name'][:50]}  ({rows[-1]['read_f0']} Hz)")
            CAST_JSON.write_text(json.dumps(cast, indent=1))


def hand_picked(char, pool_json, prefixes, cast):
    """REPLACE a character's candidates with hand-chosen voices from a saved
    keyword-search pool (the accent/age filters can't find e.g. Asian-American
    actors, whose ethnicity lives only in the free-text description)."""
    voices = json.loads((OUT / pool_json).read_text())
    PREV.mkdir(parents=True, exist_ok=True)
    rows = []
    for pre in prefixes:
        v = next(x for x in voices if x["voice_id"].startswith(pre))
        prev = PREV / f"{v['voice_id']}.mp3"
        if not prev.exists():
            prev.write_bytes(call("GET", v["preview_url"], raw=True, timeout=60))
        hf, snr = quality(prev)
        if not clean(prev):
            print(f"   skip {v['name'][:40]}: dirty source (hf {hf:.0f}, snr {snr:.0f})")
            continue
        i = len(rows) + 1
        rows.append(row(i, v, median_f0(prev), read(char, i, v, LINES[char])))
        print(f"   {char}_{i}: {v['name'][:50]}  ({rows[-1]['read_f0']} Hz)")
    cast[char] = rows
    CAST_JSON.write_text(json.dumps(cast, indent=1))


def main():
    OUT.mkdir(exist_ok=True)
    cast = json.loads(CAST_JSON.read_text()) if CAST_JSON.exists() else {}
    if sys.argv[1:2] == ["--more"]:       # --more <char> [per_brief=2]
        more(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 2, cast)
        print("done ->", CAST_JSON)
        return
    if sys.argv[1:2] == ["--ids"]:        # --ids <char> <pool.json> <id-prefix>...
        hand_picked(sys.argv[2], sys.argv[3], sys.argv[4:], cast)
        return
    chars = sys.argv[1:] or list(SPECS)
    for char in chars:
        if len(cast.get(char, [])) >= N_PICKS and all(
                (OUT / f"{char}_{i}.mp3").exists() for i in range(1, N_PICKS + 1)):
            print(f"skip {char}")
            continue
        spec, line = SPECS[char], LINES[char]
        taken = {c["voice_id"] for ch, cs in cast.items() if ch != char for c in cs}
        picks = pick(screen(char, spec, taken), spec)
        rows = []
        for i, (v, pf0) in enumerate(picks, 1):
            try:
                mp3 = read(char, i, v, line)
            except Exception as e:
                print(f"   {char}_{i} {v['name'][:40]} FAILED: {e}")
                continue
            rows.append(row(i, v, pf0, mp3))
            print(f"   {char}_{i}: {v['name'][:50]}  ({rows[-1]['read_f0']} Hz)")
        cast[char] = rows
        CAST_JSON.write_text(json.dumps(cast, indent=1))
    print("done ->", CAST_JSON)


if __name__ == "__main__":
    main()
