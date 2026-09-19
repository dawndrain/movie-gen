#!/usr/bin/env python3
# Adapted from tools/templates/make_images.py (serial submission with
# spacing — Nano Banana mass-fails under bursts). Skips existing;
# re-run = retry. Frames for FRAME_ALIAS / NO_FRAME shots are not
# generated (replay reuses b10_plaza; black shots are synthesized).
"""Usage: python3 make_images.py <stage>   stage in {anchors, frames}"""
import subprocess
import sys
import shutil
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import spec

HERE = Path(__file__).parent
GEN = HERE.parent / "gen.py"
ANCH = HERE / "anchors"
FRAMES = HERE / "frames"
SPACING = 8.0


def resolve_ref(r: str) -> Path:
    # prefer 1024px submission copies (2k refs trip "no response
    # received" submission failures — playbook payload law)
    sub = HERE / "anchors_sub" / f"{r}.png"
    if sub.exists():
        return sub
    p = ANCH / f"{r}.png"
    if p.exists():
        return p
    raise FileNotFoundError(f"ref {r} not found in {ANCH}")


def make(outdir: Path, name: str, aspect: str, prompt: str, refs: list) -> bool:
    out = outdir / f"{name}.png"
    if out.exists():
        print(f"skip {name}", flush=True)
        return True
    cmd = [sys.executable, str(GEN), "image", prompt,
           "--resolution", "2k", "--aspect_ratio", aspect]
    for r in refs:
        cmd += ["--image", str(resolve_ref(r))]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0 and res.stdout.strip():
        src = Path(res.stdout.strip().splitlines()[-1])
        shutil.copy(src, out)
        print(f"OK   {name}", flush=True)
        return True
    print(f"fail {name}: {(res.stdout + res.stderr).strip()[-200:]}", flush=True)
    return False


def main():
    stage = sys.argv[1]
    if stage == "anchors":
        jobs, outdir = list(spec.ANCHORS), ANCH
    elif stage == "frames":
        jobs = [(n, "16:9", p, spec.REFS.get(n, []))
                for n, p in spec.FRAMES.items()]
        outdir = FRAMES
    else:
        sys.exit(f"unknown stage {stage}")
    outdir.mkdir(exist_ok=True)
    jobs = [j for j in jobs if not j[3]] + [j for j in jobs if j[3]]
    for rnd in (1, 2, 3):
        pending = [j for j in jobs if not (outdir / f"{j[0]}.png").exists()]
        if not pending:
            break
        print(f"— round {rnd}: {len(pending)} to go —", flush=True)
        for n, a, p, r in pending:
            make(outdir, n, a, p, r)
            time.sleep(SPACING)
        if rnd < 3:
            time.sleep(60)
    missing = [j[0] for j in jobs if not (outdir / f"{j[0]}.png").exists()]
    print(f"done. missing: {missing or 'none'}")


if __name__ == "__main__":
    main()
