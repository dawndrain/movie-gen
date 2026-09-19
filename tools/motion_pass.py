#!/usr/bin/env python3
"""Targeted motion re-roll: delete clips that came out near-static
(score < threshold) UNLESS their shot is deliberately locked off
(kb=None in spec_animatic), then re-run the batch (whose videos_v1.sh
should already carry the fixed real-time prompt language), re-assemble
and re-storyboard.

    python3 ../tools/motion_pass.py [threshold=1.5] [--dry-run]

Run from a project folder. Balance-check yourself before big passes.
"""
import importlib.util
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from motion_score import score  # noqa: E402

PROJ = Path.cwd()
TOOLS = Path(__file__).parent
thresh = float(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1][0].isdigit() else 1.5
dry = "--dry-run" in sys.argv

s = importlib.util.spec_from_file_location("sa", PROJ / "spec_animatic.py")
spec = importlib.util.module_from_spec(s)
s.loader.exec_module(spec)
kb = {name: k for name, _, _, k in spec.SHOTS}

clips = sorted((PROJ / "outputs" / "video1").glob("*.mp4"))
todo = []
for c in clips:
    sc = score(c)
    if 0 <= sc < thresh and kb.get(c.stem) is not None:
        todo.append((sc, c))
secs = sum(max(4, round(
    (spec.SHOTS[i + 1][1] if i + 1 < len(spec.SHOTS) else spec.END) - t + 0.5))
    for i, (n, t, _, _) in enumerate(spec.SHOTS)
    if n in {c.stem for _, c in todo})
print(f"{PROJ.name}: {len(todo)} static clips to re-roll "
      f"(~{secs}s ≈ {secs * 1.5:.0f} cr fast)")
for sc, c in sorted(todo):
    print(f"  {sc:5.2f} {c.stem}")
if dry or not todo:
    sys.exit(0)
for _, c in todo:
    c.unlink()
subprocess.run(["python3", str(TOOLS / "pool_run.py"), "videos_v1.sh",
                "outputs/video1", "7", "fast"], check=True)
subprocess.run(["python3", str(TOOLS / "pool_run.py"), "videos_v1.sh",
                "outputs/video1", "7", "fast"])
subprocess.run(["python3", str(TOOLS / "mv_assemble.py"), "outputs/video1",
                "--label", "v2"], check=True)
subprocess.run(["python3", str(TOOLS / "mv_storyboard.py"),
                "--clips", "outputs/video1"], check=True)
