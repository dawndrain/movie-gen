#!/usr/bin/env python3
"""Sound-design sketch for the one creature that talks: the Hughes-organism.

Canon (ch. 18): "Its voice isn't truly audible. It arrives in Wheeler's head
like maddening static, a mosquito's whine in stereo." It IS Bart Hughes, so
this is a TREATMENT of Hughes' cast voice, not a casting: his read is used
only as a vocoder modulator — its band envelopes are imposed on a carrier, so
the words survive but no human voice does.

  organism_1_static.mp3    carrier = white noise          ("maddening static")
  organism_2_mosquito.mp3  carrier = detuned saw whines,  L != R, beating
                                                          ("whine in stereo")
  organism_3_both.mp3      1 + 2, the whine riding on the static
  organism_0_dry.mp3       Hughes' untreated read, for reference

Usage: python3 make_organism_voice.py     (one TTS call; re-run re-processes)
"""
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy.signal import stft, istft

from make_library_auditions import API, call

HERE = Path(__file__).parent
OUT = HERE / "auditions_lib"
SR = 44100
LINE = "Do you have it? No doctor. No machine. Wheeler."


def load(mp3):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-ac", "1",
                          "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def save(stereo, mp3):
    stereo = stereo / (np.abs(stereo).max() + 1e-9) * 0.8
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR),
                    "-ac", "2", "-i", "-", "-b:a", "192k", str(mp3)],
                   input=stereo.T.astype(np.float32).tobytes(), check=True)


def smooth(mag, k):
    """Blur a magnitude spectrogram across frequency: keeps formants (what
    makes the words), discards harmonics (what makes it a person)."""
    ker = np.hanning(k) / np.hanning(k).sum()
    return np.apply_along_axis(lambda c: np.convolve(c, ker, "same"), 0, mag)


def vocode(voice, carrier):
    _, _, V = stft(voice, SR, nperseg=2048, noverlap=1536)
    _, _, C = stft(carrier[:len(voice)], SR, nperseg=2048, noverlap=1536)
    env = smooth(np.abs(V), 25) / (smooth(np.abs(C), 25) + 1e-9)
    _, y = istft(C * env, SR, nperseg=2048, noverlap=1536)
    return y[:len(voice)]


def whine(n, f0):
    """A mosquito: a thin bright saw around f0 with a nervous pitch wobble."""
    t = np.arange(n) / SR
    rng = np.random.default_rng(int(f0))
    wob = np.interp(t, np.linspace(0, t[-1], 40), rng.normal(0, 0.012, 40))
    phase = 2 * np.pi * np.cumsum(f0 * (1 + wob)) / SR
    return sum(np.sin(k * phase) / k for k in range(1, 30))


def main():
    hughes = json.loads((HERE / "voices.json").read_text())["hughes"]
    dry = OUT / "organism_0_dry.mp3"
    if not dry.exists():
        dry.write_bytes(call("POST", f"{API}/text-to-speech/{hughes['voice_id']}",
                             {"text": LINE, "model_id": "eleven_multilingual_v2",
                              "voice_settings": {"stability": 0.8,
                                                 "similarity_boost": 0.75,
                                                 "speed": 0.8}}, raw=True))
    v = load(dry)
    n = len(v)
    rng = np.random.default_rng(3125)
    static = np.stack([vocode(v, rng.normal(size=n)) for _ in range(2)])
    # L and R whines a few Hz apart: the beat between ears is the "in stereo"
    mosq = np.stack([vocode(v, whine(n, 610.0)), vocode(v, whine(n, 617.0))])
    norm = lambda x: x / (np.abs(x).max() + 1e-9)
    save(static, OUT / "organism_1_static.mp3")
    save(mosq, OUT / "organism_2_mosquito.mp3")
    save(0.6 * norm(static) + norm(mosq), OUT / "organism_3_both.mp3")
    print("wrote organism_0..3")


if __name__ == "__main__":
    main()
