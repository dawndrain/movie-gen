#!/usr/bin/env python3
"""One-off: parallel regen of the v2-notes frame set (slim anchors_sub
refs submit cleanly at modest concurrency). Skips existing."""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec
from make_images import make, FRAMES

SET = ["a01_lockstep", "a02_blade", "a04_stream", "f03_stream2",
       "a09_office", "a10_radiant", "d07_missed", "d08_regulator",
       "d09_notmonsters", "d11_seventeen", "b01_citynight", "b09_oranges",
       "b10_plaza", "b12_pages", "b13_more", "b14_fivelight",
       "b15_notgoing", "b17_sitdown", "b18_promise", "d03_walkback",
       "d04_threshold2", "d05_stepover", "d06_flower2", "e01_room12"]

jobs = [(n, "16:9", spec.FRAMES[n], spec.REFS.get(n, [])) for n in SET]
for rnd in (1, 2, 3):
    pending = [j for j in jobs if not (FRAMES / f"{j[0]}.png").exists()]
    if not pending:
        break
    print(f"— round {rnd}: {len(pending)} to go —", flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        for r in pool.map(lambda j: make(FRAMES, *j), pending):
            pass
missing = [n for n in SET if not (FRAMES / f"{n}.png").exists()]
print(f"done. missing: {missing or 'none'}")
