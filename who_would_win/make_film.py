#!/usr/bin/env python3
"""Unified animatic/film builder for the WHO WOULD WIN shorts.

An episode is stills (title/winner cards, Ken Burns holds) plus action
shots. In animatic mode every shot is a still from frames/; in film mode
action shots come from outputs/video1/<shot>.mp4 (still-fallback if a clip
is missing). Announcer VO, sting and ambience are assembly layers, mixed
at speech-anchored LUFS with sidechain ducking (playbook).

Usage: python3 make_film.py tts
       python3 make_film.py build <episode> <animatic|film> <label>
"""
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import os
import importlib
spec = importlib.import_module(os.environ.get("WWW_SPEC", "spec"))

HERE = Path(__file__).parent
VO = HERE / getattr(spec, "VO_DIR", "vo")
FRAMES = HERE / "frames"
CLIPS_DIR = HERE / "outputs" / os.environ.get("WWW_CLIPS", "video1")
SEG = HERE / "outputs" / "segs"
OUT = HERE / "outputs"
KEY = (Path.home() / ".elevenlabs_key").read_text().strip()

FPS = 24
SS = 2               # supersample factor for the perspective Ken Burns
VO_IN = 0.4          # VO starts this long after the cut
# Broadcast package (2026-08-28) — sting open, card punch-ins, tighter
# pads, faster announcer. Rolled out without director sign-off; Dawn
# vetoed pending discussion. ALL of it is gated on spec.INTRO_CLIP —
# leave that unset for the classic look.
_BCAST = None        # set per-build from the spec
STILL_PAD = 1.0      # classic; 0.6 under the broadcast package
ANN_TEMPO = 1.08     # announcer-only speedup, applied only under package

CARD_RE = __import__("re").compile(
    r"(_t0_|_t1_|_z_|title|tape|winner|_sim$|_poll$|_sale$)")


def is_card(shot: str) -> bool:
    """Broadcast cards get the punch-in + flash + whoosh package —
    only when the package (spec.INTRO_CLIP) is enabled."""
    return bool(_BCAST) and bool(CARD_RE.search(shot))
DUCK = "sidechaincompress=threshold=0.02:ratio=8:attack=80:release=900"
ANCHOR_LUFS = -19.5  # speech anchor target
BED_UNDER = 17       # ambience under the anchor
STING_UNDER = 8      # title sting under the anchor

EP_BED = getattr(spec, "EP_BED", {"gorilla": "jungle", "dash": "stadium"})
EP_MUSIC = getattr(spec, "MUSIC", {})     # ep -> music/<name>.m4a score cue
SCORE_UNDER = 13                          # score under the speech anchor

SUB_FONT = "/System/Library/Fonts/Supplemental/Arial Italic.ttf"


def sub_filters(shot: str, h: int) -> str:
    """Animal-translation subtitles (spec.SUBS), burned in assembler-side."""
    out = ""
    for text, t0, t1 in getattr(spec, "SUBS", {}).get(shot, []):
        esc = (text.replace("\\", "\\\\").replace("'", "’")
                   .replace(":", "\\:").replace(",", "\\,"))
        out += (f",drawtext=fontfile={SUB_FONT}:text='{esc}':"
                f"fontsize={int(h * 0.058)}:fontcolor=white:borderw=2:"
                f"bordercolor=black@0.85:x=(w-text_w)/2:y=h-{int(h * 0.11)}:"
                f"enable='between(t,{t0},{t1})'")
    return out


def dur_of(p: Path) -> float:
    return float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip())


def lufs_of(p: Path) -> float:
    r = subprocess.run(
        ["ffmpeg", "-nostdin", "-i", str(p), "-af",
         "loudnorm=print_format=json", "-f", "null", "-"],
        capture_output=True, text=True)
    return float(json.loads(r.stderr[r.stderr.rindex("{"):
                                     r.stderr.rindex("}") + 1])["input_i"])


# ------------------------------------------------------------------ tts ----

def tts_phase():
    VO.mkdir(exist_ok=True)
    for shot, lines in spec.LINES.items():
        for i, (speaker, text) in enumerate(lines):
            out = VO / f"{shot}_{i}_{speaker}.mp3"
            if out.exists():
                print(f"skip {out.name}")
                continue
            req = urllib.request.Request(
                f"https://api.elevenlabs.io/v1/text-to-speech/{spec.CAST[speaker]}",
                data=json.dumps({"text": text,
                                 "model_id": "eleven_multilingual_v2"}).encode(),
                headers={"xi-api-key": KEY, "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=120) as r:
                out.write_bytes(r.read())
            print(f"OK   {out.name}", flush=True)


# ---------------------------------------------------------------- build ----

def kenburns_vf(idx: int, dur: float, w: int, h: int,
                punch: bool = False) -> str:
    """Quiver-free perspective push (from tools/templates/make_animatic.py).
    punch=True adds a decaying zoom-punch on the cut (broadcast cards)."""
    n = max(int(round(dur * FPS)), 2)
    move = "in" if idx % 2 == 0 else "out"
    amt = 0.045
    z = (f"(1+{amt}*on/{n - 1})" if move == "in"
         else f"({1 + amt}-{amt}*on/{n - 1})")
    if punch:
        z = f"(({z})*(1+0.10*exp(-on/3)))"
    ww, hh = w * SS, h * SS
    l, r = f"({ww}-{ww}/{z})/2", f"({ww}+{ww}/{z})/2"
    t, b = f"({hh}-{hh}/{z})/2", f"({hh}+{hh}/{z})/2"
    return (f"scale={ww}:{hh}:force_original_aspect_ratio=increase,"
            f"crop={ww}:{hh},fps={FPS},"
            f"perspective=eval=frame:interpolation=cubic:"
            f"x0='{l}':y0='{t}':x1='{r}':y1='{t}':"
            f"x2='{l}':y2='{b}':x3='{r}':y3='{b}',"
            f"scale={w}:{h},setsar=1")


def vo_files(shot: str):
    return sorted(VO.glob(f"{shot}_*_*.mp3"))


def build(episode: str, mode: str, label: str):
    global _BCAST, STILL_PAD
    shots = list(spec.EPISODES[episode])
    intro = getattr(spec, "INTRO_CLIP", None)   # e.g. "round4/www_sting"
    _BCAST = intro
    STILL_PAD = 0.6 if intro else 1.0
    if (mode == "film" and intro
            and (HERE / "outputs" / f"{intro}.mp4").exists()):
        shots = ["_sting"] + shots
    SEG.mkdir(parents=True, exist_ok=True)
    # film mode keeps clip-native 480p; animatic renders 720p from 2k stills
    w, h = (854, 480) if mode == "film" else (1280, 720)

    seg_paths, vo_gains = [], {}
    starts, t_cursor = {}, 0.0   # shot -> start time in the cut
    for idx, shot in enumerate(shots):
        clip = (HERE / "outputs" / f"{intro}.mp4" if shot == "_sting"
                else CLIPS_DIR / f"{shot}.mp4")
        use_clip = mode == "film" and clip.exists()
        vos = vo_files(shot)
        vo_dur = sum(dur_of(v) / (ANN_TEMPO if _BCAST
                                  and v.stem.endswith("_ann") else 1)
                     for v in vos)
        vo_in = getattr(spec, "VO_AT", {}).get(shot, VO_IN)
        trim = getattr(spec, "TRIM", {}).get(shot)   # (t0, t1) into the clip
        if use_clip:
            seg_dur = dur_of(clip)
            if trim:
                t0, t1 = trim[0], min(trim[1], seg_dur)
                seg_dur = t1 - t0
        else:
            seg_dur = max(spec.STILLS.get(shot, 4.0), vo_dur + vo_in + STILL_PAD)
            if mode == "film" and shot not in spec.STILLS:
                print(f"WARN {shot}: no clip yet, holding the frame")
        seg = SEG / f"{episode}_{mode}_{shot}.mov"
        # video stream
        if use_clip:
            vsrc = ["-i", str(clip)]
            vf = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1,fps={FPS}"
            if trim:
                vf = (f"trim=start={trim[0]:.3f}:end={trim[0] + seg_dur:.3f},"
                      f"setpts=PTS-STARTPTS,{vf}")
        else:
            vsrc = ["-loop", "1", "-t", f"{seg_dur:.3f}",
                    "-i", str(FRAMES / f"{shot}.png")]
            vf = kenburns_vf(idx, seg_dur, w, h,
                             punch=(mode == "film" and is_card(shot)))
        if mode == "film" and is_card(shot) and not use_clip:
            vf += ",fade=t=in:st=0:d=0.10:color=white"
        vf += sub_filters(shot, h)
        # audio: VO lines in sequence at VO_IN, normalized per line to anchor,
        # padded/trimmed to EXACTLY the video duration (concat sync law)
        acmd, fc, alabs = [], [], []
        for j, v in enumerate(vos):
            gain = ANCHOR_LUFS - lufs_of(v)
            acmd += ["-i", str(v)]
            tempo = (f"atempo={ANN_TEMPO}," if _BCAST
                     and v.stem.endswith("_ann") else "")
            fc.append(f"[{j + 1}:a]volume={gain:.1f}dB,{tempo}"
                      f"adelay={int(vo_in * 1000)}|{int(vo_in * 1000)}[a{j}]")
            alabs.append(f"[a{j}]")
        if vos:
            # speed the VO just enough to fit its window (never cut a tail)
            fit = seg_dur - vo_in - 0.15
            tempo = max(1.0, vo_dur / fit) if fit > 0 else 1.0
            tstr = f"atempo={tempo:.3f}," if tempo > 1.001 else ""
            fc.append(f"{''.join(alabs)}concat=n={len(alabs)}:v=0:a=1,"
                      f"{tstr}apad,atrim=duration={seg_dur:.3f},"
                      f"aresample=48000,asetpts=PTS-STARTPTS[vo]")
        else:
            fc.append(f"anullsrc=r=48000:cl=stereo,"
                      f"atrim=duration={seg_dur:.3f}[vo]")
        muted = shot in getattr(spec, "MUTE_CLIPS", set())
        has_audio = use_clip and not muted and subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "a",
             "-show_entries", "stream=index", "-of", "csv=p=0", str(clip)],
            capture_output=True, text=True).stdout.strip() != ""
        sfx_specs = [s for s in spec.SFX.get(shot, [])
                     if (HERE / "sfx" / f"{s[0]}.mp3").exists()]
        if (mode == "film" and is_card(shot)
                and (HERE / "sfx" / "whoosh_hit.mp3").exists()
                and not any(s[0] == "whoosh_hit" for s in sfx_specs)):
            sfx_specs.append(("whoosh_hit", 0.02))
        for name, at, *rest in sfx_specs:
            # optional third element: dB under the speech anchor (default 8)
            p = HERE / "sfx" / f"{name}.mp3"
            g = (ANCHOR_LUFS - (rest[0] if rest else 8)) - lufs_of(p)
            j = len(acmd) // 2 + 1
            acmd += ["-i", str(p)]
            ms = int(at * 1000)
            fc.append(f"[{j}:a]volume={g:.1f}dB,adelay={ms}|{ms},"
                      f"apad,atrim=duration={seg_dur:.3f}[sfx{j}]")
        sfx_labs = "".join(f"[sfx{len(alabs) + 1 + k}]" for k in range(len(sfx_specs)))
        beds = sfx_labs
        if has_audio:
            # keep the clip's native foley under the VO (playbook: measure
            # levels in LUFS; foley sits well under the speech anchor)
            # spec.FOLEY_DB: per-shot dB-under-anchor override (default 8)
            # — dialogue-forward clips (a whispered line, a host announce)
            # need less attenuation than action foley (walmart gs, 2026-08-29)
            fdb = getattr(spec, "FOLEY_DB", {}).get(shot, 8)
            fgain = (ANCHOR_LUFS - fdb) - lufs_of(clip)
            ftrim = (f"atrim=start={trim[0]:.3f}:end={trim[0] + seg_dur:.3f},"
                     f"asetpts=PTS-STARTPTS," if trim else "")
            fc.append(f"[0:a]{ftrim}volume={fgain:.1f}dB,aresample=48000,"
                      f"apad,atrim=duration={seg_dur:.3f}[foley]")
            beds += "[foley]"
        n_mix = 1 + len(sfx_specs) + (1 if has_audio else 0)
        if n_mix > 1:
            fc.append(f"[vo]{beds}amix=inputs={n_mix}:duration=first:"
                      f"normalize=0[aout]")
        else:
            fc.append("[vo]anull[aout]")
        # EVERY segment must leave with identical audio params — a stereo
        # segment in a mono stream-copy concat plays at HALF SPEED from
        # that point on (v2/v3 "slow distorted narrator", 2026-08-26)
        fc.append("[aout]aresample=48000,"
                  "aformat=sample_fmts=s16:channel_layouts=stereo[auni]")
        cmd = (["ffmpeg", "-nostdin", "-y", "-v", "error"] + vsrc + acmd +
               ["-filter_complex", ";".join([f"[0:v]{vf},trim=duration={seg_dur:.3f},setpts=PTS-STARTPTS[vout]"] + fc),
                "-map", "[vout]", "-map", "[auni]",
                "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                "-c:a", "pcm_s16le", str(seg)])
        subprocess.run(cmd, check=True)
        seg_paths.append(seg)
        starts[shot] = t_cursor
        t_cursor += seg_dur
        print(f"seg  {seg.name}  {seg_dur:.2f}s")

    # concat
    lst = SEG / f"{episode}_{mode}.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for p in seg_paths))
    cat = SEG / f"{episode}_{mode}_cat.mov"
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "concat",
                    "-safe", "0", "-i", str(lst), "-c", "copy", str(cat)],
                   check=True)
    total = dur_of(cat)

    # mix: sting at 0, bed for the whole run, both ducked under the VO track
    bed = HERE / "ambience" / f"{EP_BED.get(episode, '_none_')}_loop.m4a"
    sting = HERE / "music" / "sting.m4a"
    ins = ["-i", str(cat)]
    fc, mixins = [], ["[dial]"]
    fc.append("[0:a]asplit=2[dial][dialsc]")
    n = 1
    if sting.exists():
        gain = (ANCHOR_LUFS - STING_UNDER) - lufs_of(sting)
        ins += ["-i", str(sting)]
        # sting lands where the title shot sits (delayed-title horror open)
        st_at = starts.get(getattr(spec, "STING_AT_SHOT", ""), 0.0)
        ms = int(st_at * 1000)
        fc.append(f"[{n}:a]volume={gain:.1f}dB,afade=t=out:st=4:d=2,"
                  f"atrim=duration=6,adelay={ms}|{ms}[st]")
        mixins.append("[st]")
        n += 1
    if bed.exists():
        gain = (ANCHOR_LUFS - BED_UNDER) - lufs_of(bed)
        ins += ["-stream_loop", "-1", "-i", str(bed)]
        fc.append(f"[{n}:a]volume={gain:.1f}dB,atrim=duration={total:.3f}[bd]")
        mixins.append("[bd]")
        n += 1
    score = HERE / "music" / f"{EP_MUSIC.get(episode, '_none_')}.m4a"
    windows = getattr(spec, "SCORE_WINDOWS", {}).get(episode)
    if score.exists() and windows:
        # horror scoring: the score plays only inside (from_shot, to_shot)
        # windows — silence between them IS the false-safe beat
        gain = (ANCHOR_LUFS - SCORE_UNDER) - lufs_of(score)
        for w0_shot, w1_shot in windows:
            w0 = starts.get(w0_shot, 0.0)
            w1 = starts.get(w1_shot, total) if w1_shot else total
            wdur = w1 - w0
            if wdur <= 0.5:
                continue
            ins += ["-stream_loop", "-1", "-i", str(score)]
            ms = int(w0 * 1000)
            fc.append(f"[{n}:a]volume={gain:.1f}dB,"
                      f"atrim=duration={wdur:.3f},afade=t=in:st=0:d=0.4,"
                      f"afade=t=out:st={max(wdur - 1.2, 0):.3f}:d=1.2,"
                      f"adelay={ms}|{ms}[sc{n}]")
            mixins.append(f"[sc{n}]")
            n += 1
    elif score.exists():
        # continuous sincere score (register v2): full-length, ducked
        gain = (ANCHOR_LUFS - SCORE_UNDER) - lufs_of(score)
        ins += ["-stream_loop", "-1", "-i", str(score)]
        fc.append(f"[{n}:a]volume={gain:.1f}dB,"
                  f"atrim=duration={total:.3f}[sc]")
        mixins.append("[sc]")
        n += 1
    if len(mixins) > 1:
        fc.append(f"{''.join(m for m in mixins[1:])}amix=inputs={len(mixins) - 1}:"
                  f"duration=longest:normalize=0[bedbus]")
        fc.append("[bedbus][dialsc]" + DUCK + "[ducked]")
        fc.append(f"[dial][ducked]amix=inputs=2:duration=first:normalize=0,"
                  f"afade=t=out:st={total - 0.7:.2f}:d=0.7[mix]")
        amap = "[mix]"
    else:
        fc.append("[dialsc]anullsink")
        amap = "[dial]"
    out = OUT / f"{episode}_{mode}_{label}.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error"] + ins +
                   ["-filter_complex", ";".join(fc),
                    "-map", "0:v", "-map", amap,
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    str(out)], check=True)
    print(f"OUT  {out}  ({total:.1f}s)")


if __name__ == "__main__":
    if sys.argv[1] == "tts":
        tts_phase()
    else:
        build(sys.argv[2], sys.argv[3], sys.argv[4])
