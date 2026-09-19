#!/usr/bin/env python3
"""Per-clip QC, fired by pool_run the moment a clip lands (or run by hand):

    python3 qc_hook.py <shot> <clip.mp4>

Checks, in order of cost:
  1. motion + spike (mean inter-frame diff; max/median cut detector)
  2. dialogue word-match via a whisper CASCADE: faster-whisper base (~4s);
     escalates to faster-whisper small only if the base match is weak.
Writes outputs/qc/<shot>.json and appends a line to outputs/qc/report.txt.
Verdict vocabulary: ok | check-motion | check-cut | check-dialogue.
All verdicts are LEADS for a human/Gemini pass — nothing here re-rolls.
"""
import json
import re
import statistics
import subprocess
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import spec

QC = HERE / "outputs" / "qc"
MATCH_OK = 0.85
MAX_ADDED = 3


def motion_and_spike(clip):
    r = subprocess.run(
        ["ffmpeg", "-i", str(clip), "-vf",
         "scale=160:-2,tblend=all_mode=difference,signalstats,"
         "metadata=print:key=lavfi.signalstats.YAVG:file=-",
         "-f", "null", "-"], capture_output=True, text=True)
    frames = re.findall(
        r"pts_time:([\d.]+)\s*\nlavfi\.signalstats\.YAVG=([\d.]+)", r.stdout)
    vals = [(float(t), float(v)) for t, v in frames]
    if not vals:
        return -1.0, 0.0, 0.0
    ys = [v for _, v in vals]
    med = statistics.median(ys) or 0.01
    pt, pv = max(vals, key=lambda tv: tv[1])
    return sum(ys) / len(ys), pv / med, pt


STOP = set(("the a an and to of in is it i you he she we they was were be "
            "been on at that this so oh my me her his him its your out not "
            "no yes what with for as but by do did").split())


# If the project phoneticizes hard names in prompts ("Tk" -> "Tee-Kay"),
# fold every spelling back to one canonical token here so neither the
# respelling nor whisper's rendering of it can fail the match.
ALIASES = {}


def norm(t):
    t = t.replace("—", " ").replace("'", "").replace("-", " ").lower()
    for a, b in ALIASES.items():
        t = t.replace(a, b)
    return re.sub(r"[^a-z0-9 ]", " ", t).split()


def word_match(heard, want):
    """TWO-WAY: coverage of scripted words AND ad-libbed additions.
    A one-way match scores an invented extra line 100% — that's how
    'I am Jrail Time of Qusmans' shipped in a finished film (TK)."""
    from collections import Counter
    w, h = norm(want), norm(heard)
    if not w:
        return 1.0, []
    wc, hc = Counter(w), Counter(h)
    cover = 1 - sum(max(0, wc[x] - hc.get(x, 0)) for x in wc) / len(w)
    added = [x for x in hc if hc[x] > wc.get(x, 0)
             and x not in STOP and len(x) > 2]
    return cover, added


_models = {}


def transcribe(clip, size):
    """Energy-gated: whisper invents words over silence, so drop any
    segment whose actual audio RMS is silence-level before it can
    pollute the additions metric."""
    import numpy as np
    from faster_whisper import WhisperModel
    if size not in _models:
        _models[size] = WhisperModel(size, compute_type="int8")
    segs, _ = _models[size].transcribe(str(clip), vad_filter=False,
                                       condition_on_previous_text=False,
                                       language="en")
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(clip), "-ac", "1",
         "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    audio = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    kept = []
    for s in segs:
        w = audio[int(s.start * 16000):int(s.end * 16000)]
        rms_db = 20 * np.log10(float(np.sqrt((w ** 2).mean()) + 1e-9)) \
            if len(w) else -99.0
        if rms_db > -45.0:
            kept.append(s.text.strip())
    return " ".join(kept)


def main(shot, clip):
    QC.mkdir(parents=True, exist_ok=True)
    res = {"shot": shot, "clip": str(clip)}
    res["motion"], res["spike"], res["spike_t"] = motion_and_spike(clip)

    ov = set(spec.OVERLAY.get(shot, []))
    performed = [t for i, (sp, t) in enumerate(spec.LINES.get(shot, []))
                 if i not in ov]
    if performed:
        want = " ".join(performed)
        heard = transcribe(clip, "base")
        m, added = word_match(heard, want)
        res["whisper_model"] = "base"
        if m < MATCH_OK or len(added) > MAX_ADDED:   # cascade
            heard2 = transcribe(clip, "small")
            m2, a2 = word_match(heard2, want)
            if m2 > m:
                heard, m, added = heard2, m2, a2
            res["whisper_model"] = "small"
        res["heard"], res["match"], res["added"] = heard, round(m, 3), added

    flags = []
    if performed and (res["match"] < MATCH_OK
                      or len(res["added"]) > MAX_ADDED):
        flags.append("check-dialogue")
    if res["spike"] > 6:
        flags.append("check-cut")
    if 0 <= res["motion"] < 1.0:
        flags.append("check-motion")
    res["verdict"] = " ".join(flags) or "ok"

    (QC / f"{shot}.json").write_text(json.dumps(res, indent=1))
    line = (f"{shot:15s} {res['verdict']:30s} motion {res['motion']:5.2f} "
            f"spike {res['spike']:5.1f}x@{res['spike_t']:4.1f}s"
            + (f"  match {res['match']:.0%} ({res['whisper_model']})"
               if performed else "  (mute)"))
    with open(QC / "report.txt", "a") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main(sys.argv[1], Path(sys.argv[2]))
