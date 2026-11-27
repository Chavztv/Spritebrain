"""Clone-dashboard (trial) mix, from the Ingat/Mahal mix: sampled orchestral score (VSCO 2 CE, CC0) + procedural foley from events.json + the
Chavz voice -> out/mix.wav. 23 bars at 97.53 BPM; everything that rings past the end wraps to the start, so the
audio loops on the bar line exactly like the picture loops on frame 0."""
import json, os, sys
import numpy as np
import soundfile as sf
LIB = os.environ['LIB']; sys.path.insert(0, os.path.join(LIB, 'core', 'audio'))
import sfx, sampler as S
from sfx import SR, t_, env_exp, lp, hp, bp, noise, norm, add, compress, limit

HERE = os.path.dirname(os.path.abspath(__file__))
E = json.load(open(os.path.join(HERE, 'events.json')))
DUR, EV = E['dur'], E['ev']
N = int(round(DUR * SR)); PAD = int(6 * SR)
BEAT = DUR / 64; BAR = BEAT * 4; E8 = BEAT / 2   # 16 bars (clone)
def evt(k): return [e for e in EV if e['type'] == k]
FINAL = 31.24; SIL = FINAL                      # no silence gap in Ingat; the big hit on NARIRINIG
ACC0, TOWER, AKO = evt('stop')[0]['t'], evt('start')[0]['t'], 25.72
S.seed(1954)

# ---------------------------------------------------------------- score
CH = {'Dm': [50, 53, 57], 'Bb': [46, 50, 53], 'A': [45, 49, 52], 'F': [41, 45, 48], 'C': [48, 52, 55], 'Gm': [43, 46, 50],
      'G': [43, 47, 50], 'D': [50, 54, 57]}
PROG = ['Dm', 'Bb', 'F', 'C', 'Dm', 'Bb', 'F', 'A', 'Dm', 'Gm', 'Bb', 'F', 'Bb', 'C', 'A', 'Dm']   # 16 bars
OST = [0, 0, 3, 0, 7, 0, 2, 3]                     # the machine ostinato, as steps from the root (D D F D A D E F in D minor)
ev = []
def N_(t, inst, p, d, v, pan=0.0): ev.append((t, inst, p, d, v, pan))
for b, ch in enumerate(PROG):
    t0 = b * BAR
    if ch is None: continue
    root = CH[ch][0]; soft = b in (0, 15); big = b >= 4
    minor = ch.endswith('m')
    steps = [0, 0, 3 if minor else 4, 0, 7, 0, 2, 3 if minor else 4]
    for k in range(8):
        tt = t0 + k * E8
        if soft:
            if k % 2 == 0: N_(tt, 'cellos_pizz', root + steps[k] - 12 * (root > 47), E8 * 1.5, .5 if k == 0 else .38, -.25)
        else:
            N_(tt, 'cellos_spic', root + steps[k] - 12 * (root > 47), E8 * .9, .62 if k % 4 == 0 else .48, -.3)
            N_(tt, 'bassoon_stac', root + steps[k] - 12 * (root > 47), E8 * .8, .45, .25)
            if big and k % 2 == 0: N_(tt, 'snare', None, .1, .22, .15)
    # strings bed: chord tones, long, gentle attack
    for i, m in enumerate(CH[ch]):
        N_(t0, 'violas' if i else 'cellos', m + (12 if i else 0), BAR * .98, .26 if soft else .34, (-.4, .1, .4)[i])
    if big: N_(t0, 'violins', CH[ch][2] + 24, BAR * .98, .3, .35)
    if not soft and b % 2 == 0: N_(t0, 'tuba_stac', root - 12, BEAT * .6, .5, 0)
# horn motif over MAHAL (bar 2) and PINAKAMAHAL (16.56)
for i, (dt, m) in enumerate([(0, 62), (E8, 65), (BEAT, 69), (BEAT * 2, 67)]): N_(1.48 + dt, 'horn', m, BEAT * (1.6 if i == 3 else .7), .6, .1)
for i, m in enumerate([65, 69, 72]): N_(15.78 + i * E8, 'trumpet_stac', m, E8 * .9, .55, .2)
N_(15.78 + 3 * E8, 'trumpet', 74, BEAT * 2, .55, .2)
# xylophone: one rising note per lit grid cell, per tower floor
SC = [62, 64, 65, 67, 69, 70, 72, 74, 76]
for e in evt('cell'): N_(e['t'], 'xylophone', SC[e['k']], .3, .55, .3)
for i, e in enumerate(evt('floor')): N_(e['t'], 'xylophone', SC[i] + 12 * (i > 8), .3, .6, -.3)
# trombone chords stepping up through the tower
for i, tt in enumerate([TOWER, TOWER + BAR, TOWER + BAR * 2]):
    for m in ([50, 53, 57], [53, 57, 60], [55, 58, 62])[i]: N_(tt, 'trombone', m, BAR * .9, .42, 0)
# AKO NAMAN: brass stab; the three stamps: horn stabs
for m in [46, 50, 53, 58]: N_(AKO, 'trombone_stac', m, .4, .7, 0)
N_(AKO, 'timpani', 'D3', .6, .7, 0)
for tt, m in [(26.86, 62), (32.32, 65)]:
    for d in (0, 12): N_(tt, 'horn_stac', m - d, .35, .6, .15)
# timpani roll into the silence
k = 0
while 49.45 + k * .055 < SIL - .03: N_(49.45 + k * .055, 'timpani', 'A2', .12, .25 + .5 * k / 14, 0); k += 1
# the heaviest hit: D major tutti, gong, gran cassa
for m in [38, 50, 54, 57, 62, 66, 69]:
    N_(FINAL, 'trombone' if m < 55 else 'horn', m, BEAT * 1.5, .8, 0)
for m in [62, 66, 69, 74]: N_(FINAL, 'violins', m, BAR * 1.6, .55, .3)
N_(FINAL, 'gong', None, 4, .75, 0); N_(FINAL, 'gran_cassa', None, 2, .9, 0); N_(FINAL, 'crash', None, 2, .4, .2)
N_(38.12, 'tubular_bells', 'D5', 3, .45, -.2); N_(38.12, 'glockenspiel', 'A5', 1.5, .35, .2)
music = S.render(ev, (N + PAD) / SR, master=False)
music = S.room(music, size=.45, mix=.18)
# the work montage: the orchestra stops; the machines carry the cut alone
g = np.ones(len(music))
a, b = int(SIL * SR), int(FINAL * SR); g[a:b] = 0                          # half a beat of nothing
g = np.convolve(g, np.ones(int(.04 * SR)) / int(.04 * SR), 'same')
music *= g[:, None]
# wrap the tail past the end into the start: the score loops on the bar line
music[:PAD] += music[N:N + PAD]; music = music[:N]

# ---------------------------------------------------------------- foley
fol = np.zeros((N + PAD, 2))
def clank(f, v):
    d = .35; tt = t_(d); x = sum(np.sin(2 * np.pi * f * r * tt) * np.exp(-tt / (.08 / r)) for r in (1, 2.76, 5.4))
    return x * v * .35
def scrub(d, v):
    x = bp(noise(d), 900, 4200) * (.6 + .4 * np.sin(2 * np.pi * 14 * t_(d))); return x * np.sin(np.pi * t_(d) / d) ** .5 * v * .25
def rustle(v): d = .4; return bp(noise(d), 1500, 7000) * env_exp(d, .09) * v * .3
def rivet(v):
    d = .32; out = np.zeros(int(d * SR))
    for j in range(7): s = int(j * .045 * SR); c = sfx.clack(1.3, .5)[:len(out) - s]; out[s:s + len(c)] += c
    return out * v + lp(noise(d), 300) * env_exp(d, .1) * .25 * v
for e in EV:
    k, t, gv = e['type'], e['t'], e.get('g', .7)
    if k == 'slam': add(fol, sfx.thump(.9 * gv, 62), t); add(fol, clank(180, .5 * gv), t + .01, 1, .1)
    elif k == 'stamp': add(fol, sfx.thump(.6 * gv, 95), t); add(fol, sfx.clack(.8, .5 * gv), t, 1, -.1)
    elif k == 'cut': add(fol, sfx.click(.8, .3), t)
    elif k == 'wipe' or k == 'iris': add(fol, sfx.whoosh(.32, .5), t, 1, .2)
    elif k == 'marker': add(fol, scrub(e.get('d', .4), 1), t, 1, .15)
    elif k == 'paper' or k == 'type': add(fol, rustle(.8), t, 1, -.2)
    elif k == 'cell': add(fol, clank(300 + e['k'] * 40, .25), t, 1, .3)
    elif k == 'floor': add(fol, clank(160, .45), t, 1, -.2); add(fol, sfx.thump(.4, 80), t)
    elif k == 'stripcut': add(fol, sfx.click(1.1, .25), t)
    elif k == 'rivet': add(fol, rivet(.55 * gv), t - .03)
    elif k == 'hop': add(fol, sfx.whoosh(.15, .15), t, 1, -.1)
    elif k == 'land': add(fol, sfx.step(.35), t, 1, -.1)
    elif k == 'morph': add(fol, sfx.whoosh(.4, .3), t, 1, 0); add(fol, sfx.ding(.18), t + .35, 1, .2)
# a factory bed under the montage only (the "original sound" section)
mach = lp(sfx.brown(TOWER - ACC0), 600) * .05 + bp(noise(TOWER - ACC0), 2000, 5000) * .006 * (1 + np.sin(2 * np.pi * 6 * t_(TOWER - ACC0)))
mach = mach * 0   # Ingat: no factory bed under the montage
add(fol, mach * np.minimum(1, t_(TOWER - ACC0) / .1) * np.minimum(1, (TOWER - ACC0 - t_(TOWER - ACC0)) / .15), ACC0)
fol[:PAD] += fol[N:N + PAD]; fol = fol[:N]
fol[int(SIL * SR):int(FINAL * SR)] = 0
# room tone: level all the way (the seam stays inaudible), out for the silence
room = lp(sfx.brown(DUR), 900) * .01; fol[:, 0] += room[:N]; fol[:, 1] += room[:N]
fol[int(SIL * SR) + 200:int(FINAL * SR) - 200] *= 0

# ---------------------------------------------------------------- voice (phrase-levelled to the opening, seam word matched)
v, sr = sf.read(os.path.join(HERE, 'voice', 'voice.wav'), dtype='float32')
if v.ndim > 1: v = v.mean(axis=1)
assert sr == SR, f'voice must be {SR} Hz'
W_ = json.load(open(os.path.join(HERE, 'voice', 'words.json')))
phr, cur = [], [W_[0]]
for a_, b_ in zip(W_, W_[1:]):
    if b_['start'] - a_['end'] > .25: phr.append(cur); cur = [b_]
    else: cur.append(b_)
phr.append(cur)
def prms(x):
    x = x[np.abs(x) > .02 * np.abs(v).max()]; return np.sqrt(np.mean(x ** 2)) if len(x) else 0
ref = prms(v[int(phr[0][0]['start'] * SR):int(phr[0][-1]['end'] * SR)])
gain = np.ones(len(v))
for p in phr:
    a_, b_ = int(max(0, p[0]['start'] - .05) * SR), int(min(len(v) / SR, p[-1]['end'] + .12) * SR)
    r = prms(v[a_:b_]); gain[a_:b_] = float(np.clip(ref / r, .7, 1.8)) if r else 1.0
lw, fw = W_[-1], W_[0]
la, lb = int(lw['start'] * SR), int(min(len(v) / SR, lw['end'] + .12) * SR)
fr = prms(v[int(fw['start'] * SR):int(fw['end'] * SR)]); lr = prms(v[la:lb] * gain[la:lb])
if lr: gain[la:lb] *= float(np.clip(fr / lr, .7, 3.2))
ramp = int(.04 * SR); gain = np.convolve(np.pad(gain, ramp, mode='edge'), np.ones(ramp) / ramp, 'same')[ramp:-ramp]
v = compress(norm(v * gain, .9), thr=.2, ratio=3.0)[:N]
vb = np.zeros(N); vb[:len(v)] = v
def lv(a_, b_): s_ = vb[int(a_ * SR):int(b_ * SR)]; s_ = s_[np.abs(s_) > .02]; return 20 * np.log10(np.sqrt(np.mean(s_ ** 2)))
print(f'voice only: first word {lv(fw["start"], fw["end"]):.1f} dB | last word {lv(lw["start"], lw["end"] + .1):.1f} dB')
win = int(.08 * SR); envv = np.sqrt(np.convolve(vb ** 2, np.ones(win) / win, 'same'))
duck = 1 - .6 * np.clip(envv / (envv.max() * .25 + 1e-9), 0, 1)
duck = np.convolve(duck, np.ones(int(.15 * SR)) / int(.15 * SR), 'same')
music *= duck[:, None]; fol *= (1 - .35 * (1 - duck))[:, None]
def rms(x): return np.sqrt(np.mean(x ** 2) + 1e-12)
mus_gain = (rms(vb[vb != 0]) / 10 ** (10 / 20)) / rms(music[np.abs(music) > 1e-4])
mix = music * mus_gain + fol * .8 + np.stack([vb, vb], 1)
mix = np.stack([compress(mix[:, 0], thr=.18, ratio=3.0), compress(mix[:, 1], thr=.18, ratio=3.0)], 1)
mix = mix * (.7 / (np.abs(mix).max() + 1e-9))
mix = limit(mix * 2.5, .72)
fade = int(.025 * SR); mix[:fade] *= np.linspace(0, 1, fade)[:, None] ** .5   # no hit at sample 0 (AAC overshoot)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
sf.write(os.path.join(HERE, 'out', 'mix.wav'), mix.astype(np.float32), SR, subtype='PCM_24')
print(f'mix.wav {DUR:.2f}s, {60 / BEAT:.2f} BPM, music gain {mus_gain:.3f}')
open(os.path.join(HERE, 'CREDITS-instruments.txt'), 'w', encoding='utf-8').write('\n'.join(S.credits(sorted({e[1] for e in ev}))))
