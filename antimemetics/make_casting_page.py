#!/usr/bin/env python3
"""Build casting.html: each character's anchor portrait beside their four
library-voice candidates (with median-F0 stats), plus galleries for the era
variants, creature designs, and location plates.

Usage: python3 make_casting_page.py   (re-run any time; cheap, local only)
"""
import html
import json
import subprocess
from pathlib import Path

import numpy as np

from make_voice_auditions import LINES

HERE = Path(__file__).parent
ANCH = HERE / "anchors"
AUD = HERE / "auditions"

# char -> (portrait anchor, role line)
CAST = {
    "marion": ("marion_chief", "Chief of the Antimemetics Division"),
    "adam": ("adam_50", "Concert violinist; the immune man"),
    "kim": ("kim", "Junior researcher (a veteran who can't remember it)"),
    "hughes": ("hughes", "The engineer — human form"),
    "o5_8": ("o5_8", "Overseer"),
    "gauss": ("gauss", "Combat instructor, MTF leader"),
    "moreno": ("moreno", "Trainee field researcher"),
    "barsin": ("barsin", "Anomalous Religious Expressions field agent"),
    "hostile": ("hostile", "SCP-3125's human mouthpieces (one face, three bodies)"),
    "ulrich": (None, "ω-0 guardian ghost — voice only, no body"),
    "marness": ("marness_restored", "Founder of the Division (restored era)"),
    "grey": ("grey", "SCP-4739, the kill agent"),
    # small parts — cast 2026-09-19
    "marness_old": ("marness_old", "Marness on his deathbed, 90+ (de-ages on "
                    "camera into the restored pick — #5 is that same actor)"),
    "clay": ("clay", "The assistant who was never hired"),
    "li": ("li", "Site 167 director; sleeper"),
    "sanchez": ("sanchez", "ω-0 commander (noösphere)"),
    "lujan": ("lujan", "Conductor"),
    "bochner": ("bochner", "Screener at the staging area"),
}

EXTRAS = [
    ("marion_young", "Marion — field agent era (~1990s)"),
    ("adam_young", "Adam — young violinist era"),
]
# the one creature that talks: a treatment of Hughes' voice, not a casting
ORGANISM = [
    ("organism_1_static", "1 — static (noise carrier)"),
    ("organism_2_mosquito", "2 — mosquito whine, detuned L/R"),
    ("organism_3_both", "★ PICKED — 3 — whine riding on static"),
    ("organism_0_dry", "reference — Hughes' untreated read"),
]
CREATURES = [
    ("germ", "The germ — memory prosthesis (four pupils)", "tall"),
    ("organism_eye", "Hughes-organism — the eye opens", "wide"),
    ("gigantes", "Cryptomorpha gigantes — the horizon-walkers", "wide"),
    ("green_hand", "SCP-3125 — the green diagram", "tall"),
]
LOCATIONS = [
    ("loc_site41_ext", "Site 41 — exterior, central Colorado"),
    ("loc_cafeteria", "Site 41 — deserted cafeteria"),
    ("loc_o5_office", "O5-8's office, Site 200"),
    ("loc_warroom", "Containment Unit 3125 — the war room"),
    ("loc_bunker", "The bunker, 30 floors down"),
    ("loc_elevator", "The graffiti freight elevator"),
    ("loc_lake", "The lake in the Northwest"),
    ("loc_hospital", "The infested hospital (1990s)"),
    ("loc_ojai", "The Green place, Ojai"),
    ("loc_megalith", "SCP-9429 — the memorial"),
    ("loc_concert", "The concert hall"),
    ("loc_dead_highway", "The possessed Earth — dead highway"),
    ("loc_skull_room", "The skull boardroom, Site 167"),
    ("loc_site167", "Site 167 — the laser's edge"),
    ("loc_school", "The school under the frozen sun"),
    ("loc_barbecue", "The barbecue — Hughes' memory"),
]


def median_f0(mp3: Path) -> float:
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(mp3), "-ac", "1", "-ar", "22050",
         "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    sr, win = 22050, int(22050 * 0.04)
    f0s = []
    for i in range(0, len(x) - win, win // 2):
        w = x[i:i + win]
        if np.sqrt((w ** 2).mean()) < 0.02:
            continue
        w = w - w.mean()
        ac = np.correlate(w, w, "full")[win - 1:]
        lo, hi = int(sr / 300), int(sr / 60)
        if hi >= len(ac):
            continue
        lag = lo + int(np.argmax(ac[lo:hi]))
        if ac[lag] > 0.3 * ac[0]:
            f0s.append(sr / lag)
    return float(np.median(f0s)) if f0s else 0.0


def img_or_note(anchor, cls="port"):
    if anchor and (ANCH / f"{anchor}.png").exists():
        return f'<img class="{cls}" src="anchors/{anchor}.png" loading="lazy">'
    label = "voice only<br>(no body)" if anchor is None else "image pending"
    return f'<div class="noimg {cls}">{label}</div>'


def main():
    lib_json = HERE / "auditions_lib" / "library_cast.json"
    lib = json.loads(lib_json.read_text()) if lib_json.exists() else {}

    def gallery(items, cls):
        cells = []
        for item in items:
            name, label = item[0], item[1]
            c = item[2] if len(item) > 2 else cls
            cells.append(f'<figure>{img_or_note(name, c)}'
                         f'<figcaption>{html.escape(label)}</figcaption></figure>')
        return "".join(cells)

    cards = []
    for char, (anchor, role) in CAST.items():
        line = LINES[char]
        rows = []
        for c in lib.get(char, []):
            i = c["slot"]
            tags = " · ".join(str(c[k]).replace("_", " ") for k in
                              ("age", "accent", "descriptive", "use_case")
                              if c.get(k))
            # recording defects only — says nothing about the PERFORMANCE
            # (flat/monotone reads measure fine; that call is the director's)
            warn = (f' <span class="warn">⚠ recording: '
                    f'{html.escape(" + ".join(c["read_flags"]))}</span>'
                    if c.get("read_flags") else "")
            star = {True: "★ PICKED — ", "alt": "☆ alternate — "}.get(c.get("picked"), "")
            rows.append(
                f'<div class="cand{" picked" if star else ""}"><div class="vname">{star}{i}. '
                f'{html.escape(c["name"])} '
                f'<span class="f0">{c["read_f0"]} Hz · {html.escape(tags)}'
                f'</span>{warn}</div><audio controls preload="none" '
                f'src="auditions_lib/{char}_{i}.mp3"></audio></div>')
        if not rows:
            rows.append('<div class="cand">library candidates pending</div>')
        old = "".join(
            f'<div class="cand"><div class="vname">designed {i}</div>'
            f'<audio controls preload="none" src="auditions/{char}_{i}.mp3">'
            f'</audio></div>' for i in (1, 2, 3)
            if (AUD / f"{char}_{i}.mp3").exists())
        if old:
            rows.append('<details><summary>superseded voice-design previews'
                        f'</summary>{old}</details>')
        cards.append(f"""
<div class="card">
  {img_or_note(anchor)}
  <div class="meta">
    <h2>{char.upper().replace('_', '-')}</h2>
    <p class="role">{html.escape(role)}</p>
    <p class="line">&ldquo;{html.escape(line)}&rdquo;</p>
    {''.join(rows)}
  </div>
</div>""")

    organism = "".join(
        f'<div class="cand"><div class="vname">{html.escape(label)}</div>'
        f'<audio controls preload="none" src="auditions_lib/{name}.mp3"></audio></div>'
        for name, label in ORGANISM if (HERE / "auditions_lib" / f"{name}.mp3").exists())

    page = f"""<!doctype html><meta charset="utf-8">
<title>Antimemetics Division — casting &amp; anchors</title>
<style>
body {{ background:#101312; color:#d8ded9; font: 15px/1.45 -apple-system, sans-serif;
       max-width: 1060px; margin: 24px auto; padding: 0 16px; }}
h1 {{ font-weight:700; }} h2 {{ margin:0 0 2px; font-size:18px; color:#d9b45e; }}
h3.sec {{ margin:40px 0 10px; font-size:15px; text-transform:uppercase;
          letter-spacing:.08em; color:#97a29b; border-bottom:1px solid #2c332f;
          padding-bottom:6px; }}
.card {{ display:flex; gap:18px; margin:18px 0; padding:14px; background:#181c1a;
         border-radius:10px; }}
img.port, .noimg.port {{ width:220px; aspect-ratio:3/4; border-radius:6px;
         object-fit:cover; flex-shrink:0; }}
.noimg {{ background:#202623; color:#6a756e; display:flex; align-items:center;
          justify-content:center; text-align:center; font-size:13px; }}
.meta {{ flex:1; }}
.role {{ color:#97a29b; margin:0 0 6px; font-style:italic; }}
.line {{ color:#8fc7a4; font-style:italic; margin:4px 0 12px; }}
.cand {{ margin:8px 0; }} .vname {{ font-size:14px; margin-bottom:2px; }}
.warn {{ color:#c9803f; font-size:12px; margin-left:6px; }}
.f0 {{ color:#6a756e; font-size:12px; margin-left:6px; }}
audio {{ width:100%; max-width:440px; height:32px; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(310px,1fr));
         gap:14px; }}
.grid figure {{ margin:0; }}
.grid img, .grid .noimg {{ width:100%; border-radius:6px; }}
img.wide, .noimg.wide {{ aspect-ratio:16/9; object-fit:cover; }}
img.tall, .noimg.tall {{ aspect-ratio:3/4; object-fit:cover; }}
figcaption {{ font-size:13px; color:#97a29b; margin-top:4px; }}
p.note {{ color:#97a29b; }}
.cand.picked .vname {{ color:#d9b45e; font-weight:600; }}
details {{ margin-top:10px; color:#6a756e; font-size:13px; }}
</style>
<h1>There Is No Antimemetics Division — casting &amp; anchors</h1>
<p class="note">Four REAL library voices per character (professional actor
clones from the ElevenLabs Voice Library, screened by register — voice design
was dropped because it keeps returning the same half-dozen speakers). None
hold a voice slot yet; picks get re-added from library_cast.json. Portraits are first-look anchors: faces are invented where qntm gives
none; canon details are in characters.md. Re-roll any anchor by deleting its
PNG and re-running make_images.py.</p>
{''.join(cards)}
<h3 class="sec">Era variants &amp; remaining cast</h3>
<div class="grid">{gallery(EXTRAS, "tall")}</div>
<h3 class="sec">Creatures &amp; design objects</h3>
<div class="card"><div class="meta"><h2>HUGHES-ORGANISM</h2>
<p class="role">The only creature with lines. &ldquo;Its voice isn't truly
audible&hellip; like maddening static, a mosquito's whine in stereo.&rdquo; It is
Bart Hughes, so this is his cast voice used as a vocoder modulator
(make_organism_voice.py) — headphones for the stereo beat. The rest are sound
design, not voices: SCP-4987 = distant baying dogs, Nema = infrasonic call,
SCP-3125 speaks only through the Hostile, SCP-055 never speaks.</p>
<p class="line">DO YOU HAVE IT &mdash; NO DOCTOR. NO MACHINE &mdash; WHEELER</p>
{organism}</div></div>
<div class="grid">{gallery(CREATURES, "tall")}</div>
<h3 class="sec">Location plates</h3>
<div class="grid">{gallery(LOCATIONS, "wide")}</div>
"""
    (HERE / "casting.html").write_text(page)
    print("wrote casting.html")


if __name__ == "__main__":
    main()
