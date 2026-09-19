#!/usr/bin/env python3
"""Score clips by actual motion (mean inter-frame luma difference), and
flag hard-cut discontinuities (single-frame difference spikes).

    python3 tools/motion_score.py proj1 proj2 ...

Mechanics: each frame is downscaled to 160px, tblend=difference produces
per-pixel |frame_n - frame_{n-1}|, signalstats YAVG averages that image's
luma. The printed motion score is the mean YAVG across the clip:
< 1.0 is essentially a still, 1-3 is drifty, > 4 reads as real motion.
CAVEATS (learned the hard way): the mean is AREA-weighted, so one
dog-sized mover in a wide static room reads 0.5-1.2 while genuinely
performing; painterly/flat/dark styles under-read further. Sub-1.0 scores
are re-roll SUSPECTS, never verdicts — verify with first/mid/last frames.

The SPIKE column is max frame YAVG / median frame YAVG: a mid-clip hard
cut or teleport glitch shows as one enormous difference frame. Spike > ~6 deserves a scrub around the printed timestamp — verified causes
so far: a mid-clip hard cut (glitch OR intentional Seedance coverage cut
to the speaker), motion-smear of a very fast subject, a letterbox/aspect
snap in the first frames (Seedance re-framing away from the start image —
spike prints at ~0.0s), a small mid-clip camera jolt on a locked-off
shot, and — benign — a heavy-grain start image whose grain dissolves over
the first frames (also prints at ~0.0s; composition steady, keep the
take). Leads, not verdicts, same as the motion score.

Use both to pick targeted re-rolls instead of re-shooting whole films.
"""
import re
import statistics
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def score(clip: Path):
    r = subprocess.run(
        ["ffmpeg", "-i", str(clip), "-vf",
         "scale=160:-2,tblend=all_mode=difference,signalstats,"
         "metadata=print:key=lavfi.signalstats.YAVG:file=-",
         "-f", "null", "-"],
        capture_output=True, text=True)
    # pts_time lines precede their YAVG lines in metadata output
    frames = re.findall(r"pts_time:([\d.]+)\s*\nlavfi\.signalstats\.YAVG=([\d.]+)",
                        r.stdout)
    vals = [(float(t), float(v)) for t, v in frames]
    if not vals:
        vals2 = [float(m) for m in re.findall(r"YAVG=([\d.]+)", r.stdout)]
        vals = list(enumerate(vals2))
    if not vals:
        return -1.0, 0.0, 0.0
    ys = [v for _, v in vals]
    mean = sum(ys) / len(ys)
    med = statistics.median(ys) or 0.01
    peak_t, peak = max(vals, key=lambda tv: tv[1])
    return mean, peak / med, peak_t


if __name__ == "__main__":
    for proj in sys.argv[1:]:
        clips = sorted((ROOT / proj / "outputs" / "video1").glob("*.mp4"))
        with ThreadPoolExecutor(max_workers=8) as ex:
            scores = list(ex.map(score, clips))
        rows = sorted(zip(scores, clips))
        static = [c.stem for (s, *_), c in rows if 0 <= s < 1.5]
        print(f"== {proj}: {len(static)}/{len(rows)} near-static "
              f"(suspects, not verdicts — verify by eye)")
        for (s, spike, t), c in rows[:8]:
            print(f"  {s:6.2f}  {c.stem}")
        cuts = [((s, spike, t), c) for (s, spike, t), c in rows if spike > 6]
        if cuts:
            print(f"  -- possible mid-clip cuts/teleports (spike >6x median):")
            for (s, spike, t), c in sorted(cuts, key=lambda x: -x[0][1]):
                print(f"  {spike:5.1f}x at {t:5.1f}s  {c.stem}")
