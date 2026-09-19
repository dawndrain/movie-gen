#!/usr/bin/env python3
"""storyboard.html — every shot in order: frame, clip (if shot), VO, prompt."""
import html
import importlib
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
spec = importlib.import_module(os.environ.get("WWW_SPEC", "spec"))

HERE = Path(__file__).parent
CLIPDIR = os.environ.get("WWW_CLIPS", "video1")
OUT_HTML = os.environ.get("WWW_BOARD_OUT", "storyboard.html")
CLIPS = {c[0]: c for c in spec.CLIPS}

rows = []
for ep, shots in spec.EPISODES.items():
    rows.append(f"<h2>{ep}</h2>")
    for s in shots:
        vo = " / ".join(t for _, t in spec.LINES.get(s, []))
        clip = HERE / "outputs" / CLIPDIR / f"{s}.mp4"
        media = (f"<video controls preload=metadata src='outputs/{CLIPDIR}/{s}.mp4'></video>"
                 if clip.exists() else "<i>(still — assembler hold)</i>"
                 if s in spec.STILLS else "<i>(clip pending)</i>")
        prompt = html.escape(CLIPS[s][2]) if s in CLIPS else ""
        rows.append(
            f"<div class=shot><h3>{s}</h3>"
            f"<img src='frames/{s}.png'>{media}"
            f"<p class=vo>ANN: {html.escape(vo)}</p>"
            f"<details><summary>clip prompt</summary><p>{prompt}</p></details>"
            "</div>")

(HERE / OUT_HTML).write_text(
    "<meta charset=utf-8><title>WHO WOULD WIN — storyboard</title>"
    "<style>body{font-family:sans-serif;background:#111;color:#eee;"
    "max-width:960px;margin:2em auto}img,video{width:100%;border-radius:8px}"
    ".shot{margin:2em 0;padding:1em;background:#1c1c1c;border-radius:10px}"
    ".vo{color:#ffd75e}details{color:#999}</style>"
    "<h1>WHO WOULD WIN? — storyboard</h1>" + "".join(rows))
print(f"{OUT_HTML} written")
