#!/usr/bin/env python3
"""Blind recording-quality calibration set: FRESH library voices.

The HF/SNR gate in make_library_auditions.py does not predict the director's
ear (PROJECT_LOG 2026-09-19), and every existing audition has already been
heard with its name and ⚠ tag attached. This pulls voices nobody has heard,
deliberately WITHOUT the quality gate (the set needs the full good-to-awful
range), reads one fixed neutral line with each, levels to -18 LUFS, and writes
them under opaque filenames so neither the page nor its source leaks a name.

  auditions_lib/blind/b01.mp3 ...     the reads she rates
  auditions_lib/blind/_key.json       b01 -> voice metadata + preview path
  quality_blind.html                  the rating page (results -> paste back)

Usage: python3 make_quality_blind.py [n=40]     (re-run keeps existing clips)
"""
import json
import random
import sys
import urllib.parse

from make_library_auditions import (API, CAST_JSON, HERE, OUT, PREV, call,
                                    level)

BLIND = OUT / "blind"
KEY_JSON = BLIND / "_key.json"
LINE = ("Write everything down, because tomorrow morning you will not "
        "remember why you were afraid. I have read this file eleven times. "
        "Sit down, and tell me again from the beginning.")
SCALE = ["unusable", "bad", "somewhat poor", "okay", "good"]


def fresh_pool(heard_ids, heard_actors, rng):
    seen = {}
    for gender in ("male", "female"):
        for age in ("young", "middle_aged", "old"):
            for page in rng.sample(range(6), 2):      # not just the top sellers
                q = urllib.parse.urlencode(dict(
                    page_size=100, page=page, gender=gender, age=age,
                    language="en", accent="american"))
                for v in call("GET", f"{API}/shared-voices?{q}").get("voices", []):
                    actor = v["name"].split(" - ")[0].strip().lower()
                    if (v["voice_id"] not in heard_ids and actor not in heard_actors
                            and v.get("preview_url")):
                        seen[v["voice_id"]] = v
    return list(seen.values())


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    BLIND.mkdir(parents=True, exist_ok=True)
    PREV.mkdir(parents=True, exist_ok=True)
    key = json.loads(KEY_JSON.read_text()) if KEY_JSON.exists() else {}
    cast = json.loads(CAST_JSON.read_text())
    heard_ids = {c["voice_id"] for cs in cast.values() for c in cs}
    heard_ids |= {k["voice_id"] for k in key.values()}
    heard_actors = {c["name"].split(" - ")[0].strip().lower()
                    for cs in cast.values() for c in cs}
    rng = random.Random(3125)
    pool = fresh_pool(heard_ids, heard_actors, rng)
    rng.shuffle(pool)
    print(f"fresh pool {len(pool)}; have {len(key)} clips, want {n}")
    for v in pool:
        if len(key) >= n:
            break
        tag = f"b{len(key) + 1:02d}"
        mp3 = BLIND / f"{tag}.mp3"
        try:
            prev = PREV / f"{v['voice_id']}.mp3"
            if not prev.exists():
                prev.write_bytes(call("GET", v["preview_url"], raw=True, timeout=60))
            vid = call("POST", f"{API}/voices/add/{v['public_owner_id']}/{v['voice_id']}",
                       {"new_name": f"AMD_blind_{tag}"})["voice_id"]
            try:
                mp3.write_bytes(call("POST", f"{API}/text-to-speech/{vid}",
                                     {"text": LINE, "model_id": "eleven_multilingual_v2"},
                                     raw=True))
                level(mp3)
            finally:
                call("DELETE", f"{API}/voices/{vid}")
        except Exception as e:
            print(f"   skip {v['name'][:40]}: {e}")
            mp3.unlink(missing_ok=True)
            continue
        key[tag] = {k: v.get(k) for k in ("voice_id", "public_owner_id", "name",
                                          "gender", "age", "category",
                                          "cloned_by_count")}
        KEY_JSON.write_text(json.dumps(key, indent=1))
        print(f"   {tag}")
    rows = "".join(
        f'<div class="row" data-k="{t}"><b>{t[1:]}</b><audio controls preload="none" '
        f'src="auditions_lib/blind/{t}.mp3"></audio>'
        + "".join(f'<label><input type="radio" name="{t}" value="{i}">{s}</label>'
                  for i, s in enumerate(SCALE))
        + '<input class="note" placeholder="what\'s wrong? (optional)"></div>'
        for t in sorted(key))
    (HERE / "quality_blind.html").write_text(f"""<!doctype html><meta charset="utf-8">
<title>Recording-quality calibration (blind)</title>
<style>body{{background:#101312;color:#d8ded9;font:14px -apple-system,sans-serif;
max-width:1000px;margin:24px auto;padding:0 16px}}
.row{{display:flex;gap:10px;align-items:center;padding:6px 0;border-bottom:1px solid #222}}
audio{{height:30px;width:250px}}label{{font-size:12px;color:#97a29b;white-space:nowrap}}
.note{{flex:1;background:#181c1a;border:1px solid #2c332f;color:#d8ded9;padding:4px}}
button{{margin:16px 0;padding:8px 14px}}textarea{{width:100%;height:120px}}</style>
<h2>Recording quality — blind calibration ({len(key)} fresh voices)</h2>
<p>Voices you have never heard, all reading the same line, levelled to the same
loudness. No names, no tags, not pre-filtered — expect some to be awful. Rate
the way you did before; the note box is for words like "echoey" / "monotone"
/ "muffled" (those are what I can't measure yet). Saves as you go; "Copy
results" and paste the box back to me. Skipping is fine.</p>
{rows}<button onclick="dump()">Copy results</button><textarea id="o"></textarea>
<script>const K='amd_qblind_fresh';let s=JSON.parse(localStorage.getItem(K)||'{{}}');
const save=()=>localStorage.setItem(K,JSON.stringify(s));
document.querySelectorAll('.row').forEach(r=>{{const k=r.dataset.k;s[k]=s[k]||{{}};
r.querySelectorAll('input[type=radio]').forEach(i=>{{if(s[k].r==i.value)i.checked=true;
i.onchange=()=>{{s[k].r=i.value;save()}}}});
const n=r.querySelector('.note');n.value=s[k].n||'';n.oninput=()=>{{s[k].n=n.value;save()}}}});
function dump(){{const o=document.getElementById('o');
o.value=JSON.stringify(Object.fromEntries(Object.entries(s).filter(([k,v])=>v.r||v.n)));
o.select();navigator.clipboard&&navigator.clipboard.writeText(o.value)}}</script>""")
    print(f"wrote quality_blind.html ({len(key)} clips)")


if __name__ == "__main__":
    main()
