#!/usr/bin/env python3
"""Build per-speaker --audio reference files (anchors/voice/<sp>.m4a)
by concatenating that speaker's TTS lines in script order up to ~18s.
Playbook: pitch_check every ref before trusting it — a bad reference
faithfully reproduces the bad voice.

Usage: python3 make_voice_refs.py [speaker ...]   (default: all of CAST)
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec

HERE = Path(__file__).parent
VO = HERE / "vo"
OUT = HERE / "anchors" / "voice"
OUT.mkdir(parents=True, exist_ok=True)
TARGET = 18.0


def dur_of(p):
    return float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)


for sp in (sys.argv[1:] or sorted(spec.CAST)):
    files, total = [], 0.0
    for shot in spec.ORDER:
        for i, (s, _) in enumerate(spec.LINES.get(shot, [])):
            if s != sp:
                continue
            p = VO / f"{shot}_{i}_{sp}.mp3"
            if p.exists():
                files.append(p)
                total += dur_of(p)
            if total >= TARGET:
                break
        if total >= TARGET:
            break
    if not files:
        print(f"{sp}: no vo lines found — skipped")
        continue
    lst = OUT / f"_{sp}_concat.txt"
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in files))
    dest = OUT / f"{sp}.m4a"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", str(lst), "-t", "20", "-c:a", "aac", "-b:a", "192k",
         str(dest)], check=True)
    lst.unlink()
    print(f"{sp}.m4a  {min(total, 20):.1f}s from {len(files)} lines")
