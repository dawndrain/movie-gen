#!/usr/bin/env python3
"""Group whisper -ml 1 word timestamps into lyric lines on silence gaps.
Usage: python3 tools/words_to_lines.py <words.json> [gap=0.7] [offset=0.0]
Prints: start end text (times shifted by -offset, for trimmed masters)."""
import json
import sys

path = sys.argv[1]
gap = float(sys.argv[2]) if len(sys.argv) > 2 else 0.7
off = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
d = json.load(open(path))
toks = [(s["offsets"]["from"] / 1000, s["offsets"]["to"] / 1000,
         s["text"].strip()) for s in d["transcription"] if s["text"].strip()]
lines, cur = [], [toks[0]]
for prev, nxt in zip(toks, toks[1:]):
    if nxt[0] - prev[1] > gap:
        lines.append(cur)
        cur = []
    cur.append(nxt)
lines.append(cur)
for ln in lines:
    print(f"{ln[0][0]-off:7.2f} {ln[-1][1]-off:7.2f}  "
          + " ".join(w[2] for w in ln))
