#!/usr/bin/env python3
"""v3 repass: all frames missing from frames/ (female G + Ray), modest
parallelism, slim anchors_sub refs. Skips existing; re-run = retry."""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec
from make_images import make, FRAMES

jobs = [(n, "16:9", p, spec.REFS.get(n, []))
        for n, p in spec.FRAMES.items()]
for rnd in (1, 2, 3):
    pending = [j for j in jobs if not (FRAMES / f"{j[0]}.png").exists()]
    if not pending:
        break
    print(f"— round {rnd}: {len(pending)} to go —", flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        for _ in pool.map(lambda j: make(FRAMES, *j), pending):
            pass
missing = [j[0] for j in jobs if not (FRAMES / f"{j[0]}.png").exists()]
print(f"done. missing: {missing or 'none'}")
