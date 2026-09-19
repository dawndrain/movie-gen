#!/usr/bin/env python3
# Adapted from tools/templates/make_ambience.py. Skylight's sound map:
# the compound HUM is the load-bearing bed (established sc.1, dead at the
# crossing, back at the return, warm-undertone variant post-procedure).
# roomtone (the click: room tone + thin tinnitus) is SYNTHESIZED — a
# "quiet room tone" prompt comes back near-silent (playbook law).
# humwarm is DERIVED: the hum plus itself pitch-shifted up a perfect
# fifth at -20dB — harmonically related by construction, barely audible.
"""Usage: python3 make_ambience.py     (skips existing; re-run = retry)"""
import json
import math
import subprocess
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
AMB = HERE / "ambience"
SFX = HERE / "sfx"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

BEDS = {
    "hum": (
        "Constant low industrial HVAC drone inside a vast concrete "
        "facility: deep steady ventilation hum, faint air-handler "
        "rumble, unvarying. Steady seamless loop, no sudden events, no "
        "voices, no footsteps, no machinery clanks, no music."),
    "night": (
        "Open grassland at night: soft night air, sparse crickets, a "
        "very distant road, gentle wind in grass. Steady seamless loop, "
        "no sudden events, no voices, no owls hooting, no music."),
    "citynight": (
        "City street at night: distant traffic wash, a faint neon "
        "electrical buzz, occasional far-off car pass, soft wind "
        "between buildings. Steady seamless loop, no sudden events, no "
        "voices, no sirens, no music."),
    "park": (
        "Dawn chorus in a city park: many songbirds singing from the "
        "trees, continuous layered birdsong, wind moving the leaves, "
        "morning traffic wash behind it. Steady seamless loop, no "
        "sudden events, no voices, no dogs barking, no music."),
    "market": (
        "Busy daytime street market: continuous crowd murmur, footsteps "
        "on pavement, distant vendor activity, city air. Steady "
        "seamless loop, no sudden events, no intelligible words, no "
        "shouting, no music."),
    "bar": (
        "Small lively bar interior: continuous low crowd murmur, "
        "glasses clinking, chairs shifting on a wooden floor, warm "
        "room air. Steady seamless loop, no sudden events, no "
        "intelligible words, no music."),
    "apartment": (
        "City apartment interior at night: a refrigerator compressor "
        "running steadily, a wall clock ticking, radiator pipes "
        "clicking now and then, continuous traffic wash through the "
        "window glass. Steady seamless loop, no sudden events, no "
        "voices, no music."),
}

TARGET_LEN = 300.0
SRC_LEN = 22.0
XFADE = 2.0


def gen_bed(name: str, prompt: str) -> Path:
    raw = AMB / f"{name}_raw.mp3"
    if not raw.exists():
        req = urllib.request.Request(
            "https://api.elevenlabs.io/v1/sound-generation",
            data=json.dumps({"text": prompt,
                             "duration_seconds": SRC_LEN,
                             "prompt_influence": 0.4}).encode(),
            headers={"xi-api-key": KEY, "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=300) as r:
            raw.write_bytes(r.read())
        print(f"gen  {raw.name}")
    return raw


def lufs_of(p: Path) -> float:
    res = subprocess.run(
        ["ffmpeg", "-i", str(p), "-af", "ebur128", "-f", "null", "-"],
        capture_output=True, text=True)
    import re
    m = re.findall(r"I:\s*(-?[\d.]+)\s*LUFS", res.stderr)
    return float(m[-1]) if m else -99.0


def stitch(name: str, src: Path) -> None:
    out = AMB / f"{name}_loop.m4a"
    if out.exists():
        print(f"skip {out.name}")
        return
    eq = AMB / f"{name}_eq.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
                    "-af", "highpass=f=100,lowpass=f=7000", str(eq)],
                   check=True)
    raw_lufs = lufs_of(eq)
    if raw_lufs < -42.0:
        eq.unlink(missing_ok=True)
        raise SystemExit(
            f"{name}: raw bed at {raw_lufs:.0f} LUFS — failed generation "
            f"(needs >12dB gain); delete {name}_raw.mp3 and regenerate")
    n = math.ceil((TARGET_LEN - XFADE) / (SRC_LEN - XFADE)) + 1
    inputs, fc = [], []
    for i in range(n):
        inputs += ["-i", str(eq)]
    cur = "[0:a]"
    for i in range(1, n):
        lab = f"[x{i}]" if i < n - 1 else "[out]"
        fc.append(f"{cur}[{i}:a]acrossfade=d={XFADE}:c1=tri:c2=tri{lab}")
        cur = lab
    fc.append(f"[out]atrim=duration={TARGET_LEN},"
              f"loudnorm=I=-30:TP=-3:LRA=7[fin]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs,
                    "-filter_complex", ";".join(fc),
                    "-map", "[fin]", "-c:a", "aac", "-b:a", "160k",
                    str(out)], check=True)
    eq.unlink(missing_ok=True)
    print(f"OK   {out.name}")


def synth_roomtone() -> None:
    """Room tone + thin tinnitus whine, synthesized: low brown noise bed
    with a very quiet 7.4 kHz sine. The click's sound."""
    out = AMB / "roomtone_loop.m4a"
    if out.exists():
        print(f"skip {out.name}")
        return
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error",
         "-f", "lavfi", "-i",
         f"anoisesrc=color=brown:amplitude=0.05:duration={TARGET_LEN}",
         "-f", "lavfi", "-i",
         f"sine=frequency=7400:duration={TARGET_LEN}",
         "-filter_complex",
         "[0:a]lowpass=f=400[nb];[1:a]volume=-38dB[tin];"
         "[nb][tin]amix=inputs=2:normalize=0,"
         "loudnorm=I=-30:TP=-3:LRA=7[fin]",
         "-map", "[fin]", "-c:a", "aac", "-b:a", "160k", str(out)],
        check=True)
    print(f"OK   {out.name} (synthesized)")


def derive_hum() -> None:
    """The AUDIBLE compound hum (2026-09-05). The generated bed is nearly
    all sub-150 Hz — inaudible on laptop/TV speakers, so the first minute
    of the animatic played as silence on the director's screen. The
    stitched bed is kept as hum_sub_loop (the weight); hum_loop = sub +
    itself an octave up (-2dB) + two octaves up (-3dB) + a narrow band
    of pink-noise air-handler hiss (300-2500 Hz, -22dB). Same hum,
    now with a body small speakers can carry. humwarm/humdark derive
    from THIS, so the whole family stays harmonically one sound."""
    out = AMB / "hum_loop.m4a"
    src = AMB / "hum_sub_loop.m4a"
    if out.exists():
        print(f"skip {out.name}")
        return
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(src), "-i", str(src),
         "-i", str(src), "-f", "lavfi", "-i",
         f"anoisesrc=color=pink:amplitude=0.3:duration={TARGET_LEN}:seed=7",
         "-filter_complex",
         "[1:a]asetrate=48000*2,aresample=48000,atempo=0.5,"
         "volume=-2dB[oct];"
         "[2:a]asetrate=48000*4,aresample=48000,atempo=0.5,atempo=0.5,"
         "volume=-3dB[oct2];"
         "[3:a]highpass=f=300,lowpass=f=2500,volume=-22dB[air];"
         "[0:a][oct][oct2][air]amix=inputs=4:normalize=0:duration=first,"
         "loudnorm=I=-30:TP=-3:LRA=7[fin]",
         "-map", "[fin]", "-c:a", "aac", "-b:a", "160k", str(out)],
        check=True)
    print(f"OK   {out.name} (derived: audible hum)")


def derive_humwarm() -> None:
    """hum + itself shifted up a perfect fifth (x1.5 rate) at -20dB.
    'Nobody will consciously hear it. That's the point.'"""
    out = AMB / "humwarm_loop.m4a"
    src = AMB / "hum_loop.m4a"
    if out.exists():
        print(f"skip {out.name}")
        return
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(src), "-i", str(src),
         "-filter_complex",
         "[1:a]asetrate=48000*1.5,aresample=48000,atempo=0.6667,"
         "volume=-20dB[fifth];"
         "[0:a][fifth]amix=inputs=2:normalize=0:duration=first,"
         "loudnorm=I=-30:TP=-3:LRA=7[fin]",
         "-map", "[fin]", "-c:a", "aac", "-b:a", "160k", str(out)],
        check=True)
    print(f"OK   {out.name} (derived)")


def derive_humdark() -> None:
    """The hostile return-hum (director note 13, 2026-08-07): the same
    hum plus itself detuned a rough quarter-tone (x1.03) at -6dB — slow
    beating dissonance, sensory overload on sleep-starved ears — plus
    its sub-octave (x0.5) at -14dB for weight. Same hum, wrong."""
    out = AMB / "humdark_loop.m4a"
    src = AMB / "hum_loop.m4a"
    if out.exists():
        print(f"skip {out.name}")
        return
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(src), "-i", str(src),
         "-i", str(src),
         "-filter_complex",
         "[1:a]asetrate=48000*1.03,aresample=48000,atempo=0.9709,"
         "volume=-6dB[beat];"
         "[2:a]asetrate=48000*0.5,aresample=48000,atempo=2.0,"
         "volume=-14dB[sub];"
         "[0:a][beat][sub]amix=inputs=3:normalize=0:duration=first,"
         "loudnorm=I=-30:TP=-3:LRA=7[fin]",
         "-map", "[fin]", "-c:a", "aac", "-b:a", "160k", str(out)],
        check=True)
    print(f"OK   {out.name} (derived)")


def synth_heartbeat() -> None:
    """Heartbeat for the threshold: lub-dub at ~72bpm, low sine thumps,
    8s (covers the a12 hold)."""
    out = SFX / "heartbeat.wav"
    if out.exists():
        print(f"skip {out.name}")
        return
    beats = []
    fc = []
    t = 0.0
    i = 0
    while t < 7.6:
        for off, freq, vol in ((0.0, 58, -8), (0.18, 46, -12)):
            fc.append(f"sine=frequency={freq}:duration=0.11,"
                      f"afade=t=in:d=0.02,afade=t=out:st=0.06:d=0.05,"
                      f"volume={vol}dB,adelay={int((t+off)*1000)}"
                      f"|{int((t+off)*1000)},apad=whole_dur=8[b{i}]")
            beats.append(f"[b{i}]"); i += 1
        t += 0.833
    graph = ";".join(f"aevalsrc=0|0:s=48000:d=8[z]" .split());
    fcs = ";".join(fc) + ";" + "".join(beats) +         f"amix=inputs={len(beats)}:normalize=0:duration=first[fin]"
    subprocess.run(["ffmpeg", "-y", "-v", "error",
                    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo:d=8",
                    "-filter_complex", fcs.replace("sine=", "sine="),
                    "-map", "[fin]", str(out)], check=True)
    print(f"OK   {out.name} (synthesized)")


def synth_chime() -> None:
    """The procedure machine's release chime: eeee-onk transposed — two
    soft sine notes, down-up inverted to high-low (E5 then A4), gentle."""
    out = SFX / "chime.wav"
    if out.exists():
        print(f"skip {out.name}")
        return
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error",
         "-f", "lavfi", "-i", "sine=frequency=659:duration=0.55",
         "-f", "lavfi", "-i", "sine=frequency=440:duration=0.7",
         "-filter_complex",
         "[0:a]afade=t=in:d=0.05,afade=t=out:st=0.4:d=0.15,"
         "volume=-18dB[a];"
         "[1:a]afade=t=in:d=0.05,afade=t=out:st=0.45:d=0.25,"
         "volume=-18dB[b];[a][b]concat=n=2:v=0:a=1[fin]",
         "-map", "[fin]", str(out)], check=True)
    print(f"OK   {out.name} (synthesized)")


def gen_squeak() -> None:
    """The drawer: eeee-onk. Two notes, down-up, rusty."""
    out = SFX / "eeeonk.mp3"
    if out.exists():
        print(f"skip {out.name}")
        return
    req = urllib.request.Request(
        "https://api.elevenlabs.io/v1/sound-generation",
        data=json.dumps({
            "text": ("A metal supply drawer sliding open then shut: a "
                     "thin rising rusty squeak followed by a lower "
                     "clunking note, two distinct notes, small and "
                     "close, dry room, no other sounds"),
            "duration_seconds": 2.5,
            "prompt_influence": 0.5}).encode(),
        headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        out.write_bytes(r.read())
    print(f"OK   {out.name}")


if __name__ == "__main__":
    AMB.mkdir(exist_ok=True)
    SFX.mkdir(exist_ok=True)
    for name, prompt in BEDS.items():
        # the generated hum is the SUB layer; hum_loop is derived
        stitch("hum_sub" if name == "hum" else name, gen_bed(name, prompt))
    derive_hum()
    synth_roomtone()
    derive_humwarm()
    derive_humdark()
    synth_heartbeat()
    synth_chime()
    gen_squeak()
