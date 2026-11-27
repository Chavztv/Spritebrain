"""Original lo-fi bed made in code: assets/bed.wav (26 s, stereo, 48 kHz). The beat lands on "Number 1" (4.98 s)."""
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR, D, BPM = 48000, 26.0, 92
N = int(D * SR); B = 60 / BPM; BAR = 4 * B; T0 = 4.98 - 2 * BAR
rng = np.random.default_rng(11)
lp = lambda x, f: sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
hp = lambda x, f: sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
bp = lambda x, a, b: sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
keys, bass, drums = np.zeros((N, 2)), np.zeros(N), np.zeros((N, 2))

def put(buf, x, t, g=1.0, pan=0.0):
    s = int(t * SR)
    if s < 0: x, s = x[-s:], 0
    e = min(len(buf), s + len(x))
    if e <= s: return
    if buf.ndim == 1: buf[s:e] += x[:e - s] * g
    else:
        buf[s:e, 0] += x[:e - s] * g * np.cos((pan + 1) * np.pi / 4) * 1.414
        buf[s:e, 1] += x[:e - s] * g * np.sin((pan + 1) * np.pi / 4) * 1.414

def ep(m, d, v):
    """Soft electric piano: sine body with a short FM bell."""
    t = np.arange(int(d * SR)) / SR; f = hz(m)
    mod = 1.3 * np.exp(-t / .12) * np.sin(2 * np.pi * f * 2 * t)
    x = np.sin(2 * np.pi * f * t + mod) + .25 * np.sin(2 * np.pi * f * 2.003 * t)
    return x * np.minimum(1, t / .006) * np.exp(-t / (d * .55)) * np.minimum(1, (d - t) / .05) * v

CH = [([50, 60, 65, 69, 76], 38), ([55, 59, 65, 69, 76], 43), ([48, 59, 64, 67, 74], 36), ([45, 60, 64, 67, 71], 33)]
bars = int(np.ceil((D - T0) / BAR))
for b in range(bars):
    t = T0 + b * BAR; notes, root = CH[b % 4]
    for i, m in enumerate(notes):
        put(keys, ep(m, BAR * .98, .15), t + i * .012 + rng.uniform(0, .006), 1, -.35 + .175 * i)
    put(keys, ep(notes[-1] + 12 * (b % 2), B * 1.5, .06), t + 2.5 * B, 1, .4 if b % 2 else -.4)
    if t >= 4.9:  # the groove starts on "Number 1"
        for off, v in ((0, 1), (1.5, .7), (2.5, .85)):
            d = B * .9; tt = np.arange(int(d * SR)) / SR; f = hz(root)
            x = (np.sin(2 * np.pi * f * tt) + .35 * np.sin(4 * np.pi * f * tt)) * np.minimum(1, tt / .008) * np.exp(-tt / .35)
            put(bass, x, t + off * B, .34 * v)
        for beat in range(4):
            bt = t + beat * B
            if bt > 24.5: continue
            if beat in (0, 2):
                d = .22; tt = np.arange(int(d * SR)) / SR
                put(drums, np.sin(2 * np.pi * (50 * tt + 45 * (1 - np.exp(-tt / .03)) * .03)) * np.exp(-tt / .07), bt, .5)
            else:
                d = .16; put(drums, bp(rng.standard_normal(int(d * SR)), 900, 4200) * np.exp(-np.arange(int(d * SR)) / SR / .04), bt + .012, .11, .05)
            for h, sw in ((0, 0), (.5, .07)):
                d = .05; put(drums, hp(rng.standard_normal(int(d * SR)), 6500) * np.exp(-np.arange(int(d * SR)) / SR / .012), bt + (h + sw) * B, .035, .25)

t = np.arange(N) / SR
wow = 1 + .03 * np.sin(2 * np.pi * .4 * t)
vinyl = lp(hp(rng.standard_normal((N, 2)).T, 900), 6000).T * .004
mix = lp(keys.T, 3400).T * wow[:, None] + np.column_stack([bass, bass]) + drums + vinyl
mix *= np.interp(t, [0, 1.1, 4.9, 24.6, 25.4, 26], [.55, .7, 1, 1, .7, 0])[:, None]
mix /= np.abs(mix).max() / .7
sf.write('assets/bed.wav', mix, SR, subtype='PCM_24')
print('bed', round(len(mix) / SR, 2), 's, L/R corr', round(float(np.corrcoef(mix[:, 0], mix[:, 1])[0, 1]), 3))
