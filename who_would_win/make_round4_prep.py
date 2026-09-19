#!/usr/bin/env python3
"""Round-4 prep: populate vo4/ by text-matching lines against earlier
rounds' TTS (only changed lines get re-generated), copy kept clips into
outputs/round4/, and copy frames for reshoots that reuse an existing
start frame. Idempotent; skips existing."""
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import round4_spec as r4

HERE = Path(__file__).parent
VO4 = HERE / "vo4"
CLIPS4 = HERE / "outputs" / "round4"
FRAMES = HERE / "frames"
SUB = HERE / "frames_sub"

# older specs and their VO dirs, newest first
OLD = [("slate_spec3", "vo3"), ("batch2_spec", "vo_b2"),
       ("pilots2_spec", "vo_p2"), ("slate_spec2", "vo2"),
       ("slate_spec", "vo"), ("spec", "vo")]

# reshoots that reuse an existing frame under a new shot name
FRAME_COPIES = {"g3_swarm3": "g3_swarm2",
                "gary_football_wink2": "gary_football_wink",
                "six_pct_interject": "six_pct_shove"}

CLIP_DIRS = ["batch2", "slate2", "slate1", "pilots2", "video1"]


def main():
    VO4.mkdir(exist_ok=True)
    CLIPS4.mkdir(parents=True, exist_ok=True)

    # index old TTS by (speaker, text)
    idx = {}
    for mod, vod in OLD:
        m = __import__(mod)
        for shot, lines in m.LINES.items():
            for i, (spk, txt) in enumerate(lines):
                p = HERE / vod / f"{shot}_{i}_{spk}.mp3"
                if p.exists():
                    idx.setdefault((spk, txt), p)

    n_copy = n_need = 0
    for shot, lines in r4.LINES.items():
        for i, (spk, txt) in enumerate(lines):
            out = VO4 / f"{shot}_{i}_{spk}.mp3"
            if out.exists():
                continue
            src = idx.get((spk, txt))
            if src:
                shutil.copy(src, out)
                n_copy += 1
            else:
                n_need += 1
                print(f"TTS needed: {shot} [{spk}] {txt[:50]}...")
    print(f"vo4: {n_copy} copied, {n_need} to synthesize")

    # kept clips
    new_clip_names = {c[0] for c in r4.CLIPS}
    wanted = [s for ep in r4.EPISODES.values() for s in ep
              if s not in r4.STILLS and s not in new_clip_names]
    missing = []
    for shot in wanted:
        out = CLIPS4 / f"{shot}.mp4"
        if out.exists():
            continue
        for d in CLIP_DIRS:
            src = HERE / "outputs" / d / f"{shot}.mp4"
            if src.exists():
                shutil.copy(src, out)
                print(f"clip {shot}  <- {d}")
                break
        else:
            missing.append(shot)
    if missing:
        print(f"MISSING CLIPS: {missing}")

    # frame copies for same-frame reshoots + frames_sub for all new clips
    for new, old in FRAME_COPIES.items():
        dst = FRAMES / f"{new}.png"
        if not dst.exists():
            shutil.copy(FRAMES / f"{old}.png", dst)
    for name in new_clip_names:
        f2k = FRAMES / f"{name}.png"
        subp = SUB / f"{name}.png"
        if f2k.exists() and not subp.exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(f2k),
                            "-vf", "scale=1280:-2", str(subp)], check=True)
            print(f"sub  {name}")


if __name__ == "__main__":
    main()
