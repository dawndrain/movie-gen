#!/usr/bin/env python3
"""seed_audio fallback TTS: speak missing vo lines in the cast voice via
voice cloning from anchors/voice/narr_brian.m4a (~0.3 cr/line). Used when
the ElevenLabs character quota is exhausted (2026-07-29). Skips existing;
re-run = retry. Serial submission."""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec

HERE = Path(__file__).parent
VO = HERE / "vo"
REF = HERE / "anchors" / "voice" / "narr_brian.m4a"

only = sys.argv[1:] or None
jobs = [(s, i, sp, tx) for s in spec.ORDER
        for i, (sp, tx) in enumerate(spec.LINES[s])
        if not (VO / f"{s}_{i}_{sp}.mp3").exists()
        and (only is None or s in only)]
print(f"{len(jobs)} lines to generate")
for s, i, sp, tx in jobs:
    out = VO / f"{s}_{i}_{sp}.mp3"
    r = subprocess.run(
        ["higgsfield", "generate", "create", "seed_audio",
         "--prompt", tx, "--audio", str(REF), "--format", "mp3",
         "--sample_rate", "44100", "--wait", "--wait-timeout", "10m"],
        capture_output=True, text=True)
    urls = re.findall(r"https://\S+", r.stdout + r.stderr)
    if not urls:
        print(f"FAIL {out.name}: {(r.stderr or r.stdout)[-200:]}", flush=True)
        continue
    subprocess.run(["curl", "-sL", "-o", str(out), urls[-1]], check=True)
    print(f"OK   {out.name}", flush=True)
