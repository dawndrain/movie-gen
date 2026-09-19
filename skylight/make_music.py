#!/usr/bin/env python3
"""Skylight scratch score via Sonilo. Five cues, scored to moments not
eras (playbook): the crossing, the downtown bloom, peak mania, the walk
back, and the settled coda. Instrumental only, always.

Usage: python3 make_music.py     (skips existing; re-run = retry)"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
MUS = HERE / "music"

CUES = {
    "threshold": (45, (
        "Tense held-breath suspense build: a low string drone rising "
        "chromatically, a muffled pulsing heartbeat rhythm underneath, "
        "tightening and swelling toward a peak that never resolves, "
        "cinematic and intimate. Instrumental only, no vocals.")),
    "wonder": (60, (
        "Sparse hushed nocturne: a single soft piano over a barely-there "
        "string pad, wide open space between notes, wonder and held "
        "breath, first steps into an enormous night. Instrumental only, "
        "no vocals, no drums.")),
    "bloom": (90, (
        "Warm rising daybreak theme: gentle acoustic guitar and piano "
        "layering upward, strings blooming in one at a time, generous "
        "and open-hearted, morning light arriving. Instrumental only, "
        "no vocals.")),
    "mania": (75, (
        "Accelerating bright minimalism: interlocking marimba and piano "
        "ostinatos that keep adding layers, tempo pressing forward, "
        "beautiful but relentless, too many ideas at once, exhausting "
        "radiance. Instrumental only, no vocals.")),
    "grief": (75, (
        "Slow grave string elegy: low cello line under a thin high "
        "violin, long held notes, gray morning, a heavy walk home, "
        "quiet dignity, no resolution. Instrumental only, no vocals.")),
    "karaoke": (45, (
        "Cheerful cheesy karaoke backing track: upbeat simple synth "
        "pop with a bouncy beat and a plinky lead melody, slightly "
        "tinny like a small bar PA system. Instrumental only, no "
        "vocals.")),
    "settled": (75, (
        "Modest warm resolution: soft piano and muted strings in an "
        "even unhurried pulse, ordinary daylight, a small complete "
        "peace, ending settled and generous. Instrumental only, no "
        "vocals, no drums.")),
}


def main():
    MUS.mkdir(exist_ok=True)
    for name, (dur, prompt) in CUES.items():
        out = MUS / f"mus_{name}.m4a"
        if out.exists():
            print(f"skip {name}")
            continue
        res = subprocess.run(
            ["higgsfield", "generate", "create", "sonilo_music",
             "--prompt", prompt, "--duration", str(dur), "--wait"],
            capture_output=True, text=True)
        lines = [l for l in res.stdout.splitlines() if l.strip()]
        src = None
        for l in reversed(lines):
            tok = l.strip()
            if tok.endswith((".mp3", ".m4a", ".wav")):
                if tok.startswith("http"):
                    dl = MUS / f"_dl_{name}{Path(tok).suffix}"
                    subprocess.run(["curl", "-s", "-o", str(dl), tok],
                                   check=True)
                    src = dl
                else:
                    src = Path(tok)
                break
        if src and src.exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
                            "-af", "loudnorm=I=-30:TP=-3:LRA=9",
                            "-c:a", "aac", "-b:a", "160k", str(out)],
                           check=True)
            print(f"OK   {name}", flush=True)
        else:
            print(f"fail {name}: {(res.stdout + res.stderr)[-300:]}",
                  flush=True)


if __name__ == "__main__":
    main()
