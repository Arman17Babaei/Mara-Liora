"""Original temporary mix, 48 kHz mono. Times are seconds from frame one."""

import wave
import numpy as np
from scipy.signal import butter, sosfilt

rate = 48000
mix = np.zeros(18 * rate)
rng = np.random.default_rng(17)


def cue(start, length, gain, notes=(), noise=None, attack=0.014, decay=1):
    i = round(start * rate)
    segment = mix[i : i + round(length * rate)]
    t = np.arange(len(segment)) / rate
    y = sum(amp * np.sin(2 * np.pi * hz * t) for hz, amp in notes)
    if noise:
        sig = sosfilt(
            butter(2, noise, fs=rate, btype="bandpass", output="sos"),
            rng.normal(size=t.size),
        )
        y += sig / sig.std()
    segment += (
        gain
        * y
        * np.minimum(t / attack, 1)
        * np.exp(-decay * t)
        * np.minimum((length - t) / 0.12, 1)
    )


cue(0, 6.35, 0.021, noise=(460, 4100), attack=0.6, decay=0.17)
cue(0, 10.8, 0.031, noise=(110, 460), attack=1, decay=0.107)
for j, f in enumerate(
    [293.66, 440, 554.37, 659.26, 587.33, 440, 369.99, 493.88, 440, 329.63]
):
    cue(
        0.26 + j * 0.93,
        3.8,
        0.145,
        [(f, 1), (f * 2.002, 0.22), (f / 2, 0.36)],
        attack=0.048,
        decay=1.36,
    )
for t in [8, 9, 10]:
    cue(t, 0.18, 0.065, [(710, 0.51)], (1500, 3300), attack=0.002, decay=42)
for j in range(8):
    cue(
        11 + j * 0.81,
        3,
        0.14 if not j else 0.076,
        [(220, 1), (441, 0.57), (593, 0.35), (891, 0.21), (1349, 0.11)],
        attack=0.006,
        decay=1.53,
    )
cue(11.86, 0.68, 0.054, noise=(620, 1650), attack=0.19, decay=2)
cue(
    13.25,
    4.68,
    0.112,
    [(293.66, 1), (440, 0.68), (587.33, 0.44), (879, 0.31), (1108.73, 0.19)],
    attack=0.64,
    decay=0.39,
)
for t in rng.uniform(15.42, 17.92, 133):
    cue(
        t,
        0.13,
        rng.uniform(0.012, 0.065),
        noise=(790, rng.uniform(1800, 6800)),
        attack=0.001,
        decay=44,
    )
mix[-9600:] *= np.linspace(1, 0, 9600)
with wave.open("work/score.wav", "wb") as out:
    out.setparams((1, 2, rate, 0, "NONE", "NONE"))
    out.writeframes((mix * 26800 / max(abs(mix))).astype("<i2").tobytes())
