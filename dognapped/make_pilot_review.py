#!/usr/bin/env python3
"""Pilot QC + review page: motion scores, first/mid/last contact strips,
whisper transcripts of dialogue shots vs script, all on one HTML page.

Usage: python3 make_pilot_review.py shot1 shot2 ...
"""
import html
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec

HERE = Path(__file__).parent
CLIPS = HERE / "outputs" / "video1"
QC = HERE / "outputs" / "pilot_qc"


def dur_of(p):
    return float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)


def motion(p):
    r = subprocess.run(
        ["ffmpeg", "-i", str(p), "-vf",
         "scale=160:-2,tblend=all_mode=difference,signalstats,"
         "metadata=print:key=lavfi.signalstats.YAVG:file=-",
         "-f", "null", "-"], capture_output=True, text=True)
    vals = [float(m) for m in re.findall(r"YAVG=([\d.]+)", r.stdout)]
    return sum(vals) / len(vals) if vals else -1.0


def contact(p, out):
    d = dur_of(p)
    frames = []
    for k, t in enumerate([0.2, d / 2, d - 0.3]):
        f = QC / f"_f{k}.png"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}",
                        "-i", str(p), "-frames:v", "1", str(f)], check=True)
        frames.append(f)
    subprocess.run(["ffmpeg", "-y", "-v", "error",
                    *sum([["-i", str(f)] for f in frames], []),
                    "-filter_complex",
                    "[0][1][2]hstack=3,scale=1280:-1", str(out)], check=True)


def transcribe(p):
    cached = QC / (p.stem + ".txt")
    if cached.exists():
        return cached.read_text().strip().replace("\n", " ")
    out = subprocess.run(
        ["whisper", str(p), "--model", "small", "--language", "en",
         "--output_format", "txt", "--output_dir", str(QC),
         "--fp16", "False"], capture_output=True, text=True)
    txt = QC / (p.stem + ".txt")
    return txt.read_text().strip().replace("\n", " ") if txt.exists() else "?"


shots = sys.argv[1:]
QC.mkdir(parents=True, exist_ok=True)
rows = []
for s in shots:
    clip = CLIPS / f"{s}.mp4"
    if not clip.exists():
        rows.append(f"<h2>{s} — MISSING</h2>")
        continue
    m = motion(clip)
    sheet = QC / f"{s}_strip.jpg"
    contact(clip, sheet)
    ov = set(spec.OVERLAY.get(s, []))
    script = " / ".join(t for i, (sp, t) in enumerate(spec.LINES[s])
                        if i not in ov)
    heard = transcribe(clip) if script else ""
    rows.append(
        f"<h2>{s} — motion {m:.2f}, {dur_of(clip):.1f}s</h2>"
        f'<video controls preload="metadata" width="640" '
        f'src="outputs/video1/{s}.mp4"></video>'
        f'<img src="outputs/pilot_qc/{s}_strip.jpg" width="960"><br>'
        + (f"<p><b>script:</b> {html.escape(script)}<br>"
           f"<b>whisper heard:</b> {html.escape(heard)}</p>" if script
           else "<p>(mute shot)</p>"))
    print(f"{s}: motion {m:.2f}")

(HERE / "pilot_review.html").write_text(
    '<!doctype html><meta charset="utf-8"><title>DOGNAPPED pilots</title>'
    '<style>body{background:#141417;color:#e8e8ea;font:15px/1.5 '
    '-apple-system,sans-serif;max-width:1000px;margin:24px auto}'
    'h2{color:#fc6}img{display:block;margin:8px 0}</style>'
    '<h1>DOGNAPPED — pilot round</h1>' + "".join(rows))
print("wrote pilot_review.html")
