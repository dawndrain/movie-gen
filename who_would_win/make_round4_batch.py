#!/usr/bin/env python3
"""Emit round4.sh from round4_spec.CLIPS (same shot table the assembler
and storyboard use, so they can't drift)."""
import shlex
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import round4_spec as r4

HERE = Path(__file__).parent
lines = ["#!/bin/bash", "# round 4: genre pass + director notes 2026-08-28"]
for name, dur, prompt, genre in r4.CLIPS:
    lines.append(
        f"gen {name} {dur} {shlex.quote(prompt)} "
        f"--start-image frames_sub/{name}.png --aspect_ratio 16:9 "
        f"--genre {genre}")
(HERE / "round4.sh").write_text("\n".join(lines) + "\n")
print(f"round4.sh: {len(r4.CLIPS)} shots")
