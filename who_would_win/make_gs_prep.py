#!/usr/bin/env python3
"""Walmart gameshow prep: audience-reaction SFX (ElevenLabs sound-gen),
the PA-EQ'd muzak cue, frames_sub downscales, reused-clip copies, and
the walmart_gs.sh batch emit. Idempotent; skips existing."""
import json
import shlex
import subprocess
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import walmart_gs_spec as gs

HERE = Path(__file__).parent
SFX = HERE / "sfx"
MUS = HERE / "music"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

SOUNDS = {
 "crowd_cheer_big": (5.0, "A large indoor television studio audience "
    "erupts in a big burst of cheering and applause, whoops and "
    "clapping swelling then settling, no music, no spoken words, no "
    "other sounds."),
 "crowd_oooh": (3.0, "A television studio audience gives an intrigued "
    "rising 'oooh' of anticipation together, no music, no spoken "
    "words, no applause."),
 "crowd_awww": (3.0, "A television studio audience gives a warm "
    "disappointed sympathetic 'awww' together, falling in pitch, no "
    "music, no spoken words, no applause."),
 "crowd_boo": (4.0, "A television studio audience boos, low good-"
    "natured pantomime booing from many voices, no music, no spoken "
    "words, no applause."),
 "crowd_groan": (3.0, "A television studio audience groans in unison, "
    "a big deflated collective groan, no music, no spoken words."),
 "applause_polite": (4.5, "Warm polite television studio audience "
    "applause, steady clapping with a gentle swell and natural decay, "
    "no cheering, no music, no voices."),
 "register_beep": (1.0, "A single supermarket checkout barcode scanner "
    "beep, one short clean electronic beep, no other sounds."),
 "airhorn_blast": (2.0, "One loud handheld air horn blast, sharp "
    "sustained honk with a hard start and stop, outdoors, no other "
    "sounds."),
 "clock_tick": (10.0, "A gameshow countdown clock ticking loudly and "
    "steadily, exactly one dry mechanical tick per second, perfectly "
    "even, no music, no bell, no other sounds."),
 "gs_sting": (3.0, "A bright retro television gameshow brass sting, "
    "quick rising fanfare flourish ending on a big major chord hit, "
    "punchy and clean, no vocals, no other sounds."),
}


def gen_sfx():
    for name, (dur, prompt) in SOUNDS.items():
        out = SFX / f"{name}.mp3"
        if out.exists():
            print(f"skip {name}")
            continue
        req = urllib.request.Request(
            "https://api.elevenlabs.io/v1/sound-generation",
            data=json.dumps({"text": prompt, "duration_seconds": dur,
                             "prompt_influence": 0.5}).encode(),
            headers={"xi-api-key": KEY, "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=300) as r:
            out.write_bytes(r.read())
        print(f"OK   {name}", flush=True)


def pa_muzak():
    """Ceiling-speaker version of the adopted cue: trim the fade tail
    (loops via -stream_loop), band-limit, touch of slap reverb."""
    out = MUS / "walmart_muzak3a_pa.m4a"
    if out.exists():
        print("skip walmart_muzak3a_pa")
        return
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(MUS / "walmart_muzak3a.m4a"),
         "-af", "atrim=1:52,asetpts=PTS-STARTPTS,highpass=f=200,"
                "lowpass=f=3800,aecho=0.7:0.25:40:0.25,"
                "afade=t=in:d=0.15,afade=t=out:st=50.7:d=0.3",
         "-c:a", "aac", "-b:a", "160k", str(out)], check=True)
    print("OK   walmart_muzak3a_pa")


def prep_media():
    sub = HERE / "frames_sub"
    for name, *_ in gs.CLIPS:
        f2k = HERE / "frames" / f"{name}.png"
        subp = sub / f"{name}.png"
        if f2k.exists() and not subp.exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(f2k),
                            "-vf", "scale=1280:-2", str(subp)], check=True)
            print(f"sub  {name}")
    clips_dir = HERE / "outputs" / "walmart_gs"
    clips_dir.mkdir(parents=True, exist_ok=True)
    new_names = {c[0] for c in gs.CLIPS}
    for shot in gs.ORDER:
        if shot in gs.STILLS or shot in new_names:
            continue
        dst = clips_dir / f"{shot}.mp4"
        if dst.exists():
            continue
        for d in ["round4", "batch2"]:
            src = HERE / "outputs" / d / f"{shot}.mp4"
            if src.exists():
                subprocess.run(["cp", str(src), str(dst)])
                print(f"clip {shot} <- {d}")
                break
        else:
            print(f"MISSING reused clip: {shot}")


def emit_batch():
    lines = ["#!/bin/bash", "# walmart gameshow restructure 2026-08-29"]
    for name, dur, prompt, genre in gs.CLIPS:
        extra = "".join(f" --audio {r}" for r in gs.AUDIO_REFS.get(name, []))
        lines.append(
            f"gen {name} {dur} {shlex.quote(prompt)} "
            f"--start-image frames_sub/{name}.png --aspect_ratio 16:9 "
            f"--genre {genre}{extra}")
    (HERE / "walmart_gs.sh").write_text("\n".join(lines) + "\n")
    print(f"walmart_gs.sh: {len(gs.CLIPS)} shots")


if __name__ == "__main__":
    gen_sfx()
    pa_muzak()
    prep_media()
    emit_batch()
