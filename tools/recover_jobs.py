#!/usr/bin/env python3
"""Recover completed-but-undownloaded Seedance jobs (client died / no
response received). Completed jobs download FREE from result_url.

    python3 tools/recover_jobs.py proj1 proj2 ...

Matches each recent completed seedance job to a shot by comparing
params.prompt against the prompts in <proj>/videos_v1.sh, and downloads
into <proj>/outputs/video1/<shot>.mp4 if missing.
"""
import json
import shlex
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

jobs = json.loads(subprocess.run(
    ["higgsfield", "generate", "list", "--json"],
    capture_output=True, text=True).stdout)
done = [j for j in jobs
        if j.get("job_type") == "seedance_2_0"
        and j.get("status") == "completed" and j.get("result_url")]
print(f"{len(done)} completed seedance jobs visible")

for proj in sys.argv[1:]:
    sh = ROOT / proj / "videos_v1.sh"
    outdir = ROOT / proj / "outputs" / "video1"
    outdir.mkdir(parents=True, exist_ok=True)
    if not sh.exists():
        continue
    shots = []
    for line in sh.read_text().splitlines():
        if line.startswith("gen "):
            toks = shlex.split(line)
            shots.append((toks[1], toks[3]))
    n = 0
    for name, prompt in shots:
        dest = outdir / f"{name}.mp4"
        if dest.exists():
            continue
        key = prompt[:180]
        for j in done:
            if (j.get("params", {}).get("prompt") or "")[:180] == key:
                try:
                    urllib.request.urlretrieve(j["result_url"], dest)
                    print(f"RECOVERED {proj}/{name}")
                    n += 1
                except Exception as e:
                    print(f"dl failed {proj}/{name}: {e}")
                break
    print(f"{proj}: recovered {n}")
