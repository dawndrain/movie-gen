#!/usr/bin/env python3
"""Uniform-color decision page (2026-09-05): phase-A saturation options on
existing frames + regenerated uniform-hue variants, each shown under the
phase A and phase G grades. Writes compare/graded/*.jpg + color_compare.html."""
import subprocess, sys, html
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import spec
from make_animatic import grade_vf

HERE = Path(__file__).parent
OUT = HERE / "compare" / "graded"; OUT.mkdir(parents=True, exist_ok=True)

def grade(ph):
    g = f"eq=saturation={ph['sat']}:contrast={ph['con']}:brightness={ph['bri']}:gamma={ph['gam']}"
    if abs(ph["warm"]) > 1e-6:
        g += f",colorbalance=rm={ph['warm']:.3f}:bm={-ph['warm']:.3f}"
    return g

def render(src, name, ph):
    dst = OUT / f"{name}.jpg"
    if not dst.exists():
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf",
                        f"scale=960:-1,{grade(ph)}", "-q:v", "3", str(dst)], check=True)
    return f"compare/graded/{dst.name}"

SATS = [0.35, 0.50, 0.65]
BASE = ["a08_breakroom", "a09_office", "a05_drawer", "a01_lockstep"]
A, G = spec.PHASES["A"], spec.PHASES["G"]
parts = ['<!doctype html><meta charset="utf-8"><title>SKYLIGHT — uniform color options</title>',
 '<style>body{background:#141417;color:#e8e8ea;font:15px/1.6 -apple-system,sans-serif;max-width:1500px;margin:24px auto;padding:0 12px}'
 'h1,h2{color:#7ac}.row{display:flex;gap:8px;margin:8px 0 18px}.row div{flex:1}.row img{width:100%;border-radius:6px}'
 '.cap{color:#aab;font-size:13px}.note{color:#c95}</style>',
 '<h1>SKYLIGHT — "still all gray": the options</h1>',
 '<p>The uniform is a pale grey-blue button-up on purpose (sameness, not gray), but the compound is graded at '
 'phase A saturation 0.35, which crushes what little blue there is — and the raw frames carry so little chroma that '
 'the planned "blue quietly returns in phase G" payoff never shows either. Two independent knobs: the <b>grade</b> '
 '(free, assembly-only) and the <b>hue baked into the frames</b> (a ~40-frame repass, a few credits each).</p>',
 '<h2>Knob 1 — phase A saturation (current 0.35 → 0.50 → 0.65). Free.</h2>']
for s in BASE:
    parts.append('<div class="row">')
    for sat in SATS:
        ph = dict(A, sat=sat)
        p = render(HERE / "frames" / f"{s}.png", f"{s}_A{int(sat*100)}", ph)
        parts.append(f'<div><img src="{p}"><div class="cap">{s} — phase A, sat {sat}{" (current)" if sat==0.35 else ""}</div></div>')
    parts.append('</div>')
parts.append('<h2>Knob 2 — a stronger hue in the uniform itself (regenerated frames), shown under the phase A grade (compound) and the phase G grade (epilogue)</h2>')
parts.append('<p class="note">Rows: current grey-blue / cornflower blue / sage green. Columns: raw frame, phase A (sat 0.35), phase A (sat 0.50), phase G.</p>')
for s in ["a08_breakroom", "a05_drawer"]:
    for v, label in [(None, "current grey-blue"), ("blue", "cornflower blue"), ("sage", "sage green")]:
        src = HERE / "frames" / f"{s}.png" if v is None else HERE / "compare" / f"uniform_{v}_{s}.png"
        if not src.exists():
            parts.append(f'<p class="note">{s} / {label}: frame not generated yet</p>'); continue
        tag = f"{s}_{v or 'cur'}"
        raw = render(src, f"{tag}_raw", spec.PHASES["FULL"])
        a35 = render(src, f"{tag}_A35", A); a50 = render(src, f"{tag}_A50", dict(A, sat=0.50)); g = render(src, f"{tag}_G", G)
        parts.append(f'<div class="row"><div><img src="{raw}"><div class="cap">{s} · {label} · raw</div></div>'
                     f'<div><img src="{a35}"><div class="cap">phase A sat 0.35</div></div>'
                     f'<div><img src="{a50}"><div class="cap">phase A sat 0.50</div></div>'
                     f'<div><img src="{g}"><div class="cap">phase G (epilogue)</div></div></div>')
parts.append('<p>My recommendation: cornflower-blue shirts in the frames + phase A at 0.45. The compound still reads muted and identical, but the shirts are visibly <i>a color</i>, and the phase G return finally has something to return.</p>')
(HERE / "color_compare.html").write_text("\n".join(parts))
print("wrote color_compare.html")
