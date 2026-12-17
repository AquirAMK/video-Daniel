#!/usr/bin/env python3
"""Musikbett taktgenau auf die Videolänge schneiden.

Das Video startet auf dem Downbeat von --start-bar (Kick liegt exakt auf t = 0). Optional springt
das Bett phrasengenau von --jump-from nach --jump-to (z. B. ins Outro), damit der Schlussschlag
(--hit-bar) direkt nach dem letzten Wort liegt. Übergang: 6-ms-Crossfade unmittelbar vor dem Kick.
Takt-Nummern sind relativ zum ersten erkannten Downbeat (Takt 1) aus music_analyze.py.

Aufruf:
  python3 make_bgm.py musik.wav beats.json bgm.wav grid.json --start-bar 6 --length 60.5 \
      [--jump-from 24 --jump-to 96 --hit-bar 101] [--fade-out 0.3]
grid.json enthält Beat-Raster, Downbeats und Sprung-/Schlussschlag-Zeit in Video-Zeit.
"""
import argparse
import json

import numpy as np
import soundfile as sf

ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("beats_json")
ap.add_argument("out_wav")
ap.add_argument("out_grid")
ap.add_argument("--start-bar", type=int, required=True)
ap.add_argument("--length", type=float, required=True, help="Videolänge in Sekunden")
ap.add_argument("--jump-from", type=int, help="Takt, an dem das Bett verlassen wird")
ap.add_argument("--jump-to", type=int, help="Takt, auf den gesprungen wird")
ap.add_argument("--hit-bar", type=int, help="Takt mit dem Schlussschlag (nur zur Info im Raster)")
ap.add_argument("--fade-out", type=float, default=0.30)
a = ap.parse_args()

y, sr = sf.read(a.src, always_2d=True)
r = json.load(open(a.beats_json))
P = r["beat_period"]
BAR = 4 * P
D1 = r["downbeats"][0]


def bar_time(rel):
    return D1 + (rel - 1) * BAR


def onset_near(t, win=0.015):
    """Anschlag nahe t: erster Punkt, an dem die 1-ms-Hüllkurve 25 % des Spitzenwerts der
    folgenden 30 ms erreicht."""
    lo, hi = int((t - win) * sr), int((t + win + 0.03) * sr)
    x = y[lo:hi].mean(axis=1)
    n = int(0.001 * sr)
    env = np.sqrt(np.convolve(x * x, np.ones(n) / n, mode="same"))
    j = int(np.argmax(env > 0.25 * env.max()))
    return (lo + j) / sr


PRE = 0.003  # 3 ms vor dem Transienten schneiden
A0 = onset_near(bar_time(a.start_bar))
if a.jump_from and a.jump_to:
    A1, B0 = onset_near(bar_time(a.jump_from)), onset_near(bar_time(a.jump_to))
    segA = y[int((A0 - PRE) * sr): int((A1 - PRE) * sr)]
    segB = y[int((B0 - PRE) * sr):]
    xf = int(0.006 * sr)
    tailA = y[int((A1 - PRE) * sr): int((A1 - PRE) * sr) + xf]
    w = np.linspace(0, np.pi / 2, xf)[:, None]
    bed = np.concatenate([segA, tailA * np.cos(w) + segB[:xf] * np.sin(w), segB[xf:]])
    splice_t = A1 - A0
    print(f"Sprung Takt {a.jump_from} → {a.jump_to} bei {splice_t:.3f} s Video-Zeit")
else:
    bed = y[int((A0 - PRE) * sr):]
    splice_t = None

bed = bed[int(PRE * sr):].copy()  # Kick exakt auf t = 0
fi = int(0.003 * sr)
bed[:fi] *= np.linspace(0, 1, fi)[:, None]
n = int(a.length * sr)
if len(bed) < n:
    raise SystemExit(f"Musik zu kurz: {len(bed) / sr:.2f} s < {a.length} s")
bed = bed[:n]
fo = int(a.fade_out * sr)
bed[-fo:] *= np.cos(np.linspace(0, np.pi / 2, fo))[:, None] ** 2
sf.write(a.out_wav, bed.astype(np.float32), sr, subtype="PCM_24")

hit_t = None
if a.hit_bar:
    if splice_t is not None and a.hit_bar >= a.jump_to:
        hit_t = splice_t + (onset_near(bar_time(a.hit_bar)) - B0)
    else:
        hit_t = onset_near(bar_time(a.hit_bar)) - A0
    print(f"Schlussschlag (Takt {a.hit_bar}) bei {hit_t:.3f} s – Endkarten-Linie hierauf legen")

grid = {
    "beat_period": P,
    "bar": BAR,
    "splice_t": round(splice_t, 4) if splice_t is not None else None,
    "final_hit_t": round(hit_t, 4) if hit_t is not None else None,
    "downbeats": [round(k * BAR, 4) for k in range(int(a.length / BAR) + 1)],
    "beats": [round(k * P, 4) for k in range(int(a.length / P) + 1)],
}
json.dump(grid, open(a.out_grid, "w"), indent=1)
print(f"Bett: {len(bed) / sr:.3f} s, {sr} Hz, {60 / P:.2f} BPM, Takt {BAR:.4f} s → {a.out_wav}")
