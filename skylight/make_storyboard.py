#!/usr/bin/env python3
"""Skylight storyboard page: every shot in order with its PHASE-GRADED
thumbnail, phase tag, dialogue, and hold — the review artifact beside
the animatic mp4. Thumbnails are graded with the same filter chain the
animatic uses, so the color argument is visible at a glance.

Usage: python3 make_storyboard.py"""
import html
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec
from make_animatic import frame_path, grade_vf

HERE = Path(__file__).parent
THUMBS = HERE / "storyboard_thumbs"

SCENE_BREAKS = {
    "a01_lockstep": "ACT ONE — the compound (phase A)",
    "a13_crossing": "THE CROSSING (the hum cuts dead)",
    "b03_iris": "THE PARK (phase B — first bloom)",
    "b09_oranges": "THE CITY (phase B→C)",
    "b16_reading": "NIGHT THREE (the centerpiece)",
    "c02_click": "THE CLICK (phase D — same rooms, regraded)",
    "d01_floor": "ACT THREE — the return (phase E)",
    "e01_room12": "ROOM 12 (E → F → black → G)",
    "f01_drawer2": "CODA (phase G — settled)",
}


def thumb(shot: str) -> str:
    out = THUMBS / f"{shot}.jpg"
    src = frame_path(shot)
    if not out.exists():
        vf = "scale=640:-2"
        g = grade_vf(shot)
        if g:
            vf = g + "," + vf
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
                        "-vf", vf, "-q:v", "4", str(out)], check=True)
    return f"storyboard_thumbs/{out.name}"


def main():
    THUMBS.mkdir(exist_ok=True)
    rows = []
    for i, shot in enumerate(spec.ORDER):
        if shot in SCENE_BREAKS:
            rows.append(f"<h2>{html.escape(SCENE_BREAKS[shot])}</h2>")
        ph = spec.PHASE_OF[shot]
        lines = spec.LINES[shot]
        dlg = "".join(
            f"<div class='ln'><b>{sp.upper()}</b> {html.escape(tx)}</div>"
            for sp, tx in lines)
        if not lines:
            hold = spec.SILENT_HOLD.get(shot, 4.0)
            dlg = f"<div class='ln mute'>— silent, {hold:.1f}s hold —</div>"
        alias = (f" <span class='alias'>(frame: "
                 f"{spec.FRAME_ALIAS[shot]}, regraded)</span>"
                 if shot in spec.FRAME_ALIAS else "")
        rows.append(
            f"<div class='shot'><img src='{thumb(shot)}' loading='lazy'>"
            f"<div class='meta'><b>{i:02d} {shot}</b> "
            f"<span class='ph ph{ph}'>{ph}</span>{alias}{dlg}</div></div>")
    (HERE / "storyboard.html").write_text(
        '<!doctype html><meta charset="utf-8"><title>SKYLIGHT — '
        'storyboard</title><style>body{background:#101013;color:#e8e8ea;'
        'font:15px/1.5 -apple-system,sans-serif;max-width:1000px;margin:'
        '24px auto;padding:0 12px}h2{color:#7ac;margin:34px 0 10px}'
        '.shot{display:flex;gap:16px;padding:10px;background:#1a1a1f;'
        'border-radius:10px;margin:10px 0}.shot img{width:400px;'
        'border-radius:6px;flex:none;align-self:flex-start}.meta{flex:1}'
        '.ln{margin:6px 0;color:#cfd2d8}.ln b{color:#8ab4f8;'
        'margin-right:6px}.mute{color:#777}.alias{color:#c95;font-size:'
        '12px}.ph{font-size:11px;padding:1px 7px;border-radius:9px;'
        'background:#333;margin-left:6px}</style>'
        '<h1>SKYLIGHT — storyboard (animatic v1)</h1>'
        '<p>Thumbnails carry the assembly-time phase grade; the graded '
        'drift A→C→D→F→G is the film\'s spine. Review against '
        'outputs/animatic_v1.mp4.</p>' + "".join(rows))
    print("wrote storyboard.html")


if __name__ == "__main__":
    main()
