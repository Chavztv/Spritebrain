"""chavzloop 008 (kino-montage) mix: sampled orchestral score (VSCO 2 CE, CC0) + procedural foley from events.json
+ the Chavz voice -> out/mix.wav. 26 bars at 119.08 BPM; everything that rings past the end wraps to the start, so
the audio loops on the bar line exactly like the picture loops on frame 0. Adapted from the Mahal kino trial mix."""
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
BEAT = DUR / 104; BAR = BEAT * 4; E8 = BEAT / 2
def evt(k): return [e for e in EV if e['type'] == k]
ACC0 = evt('stripcut')[0]['t']            # the style montage (the build)
S.seed(2008)

# ---------------------------------------------------------------- score (D minor machine ostinato)
CH = {'Dm': [50, 53, 57], 'Bb': [46, 50, 53], 'A': [45, 49, 52], 'F': [41, 45, 48], 'C': [48, 52, 55], 'Gm': [43, 46, 50]}
PROG = ['Dm', 'Bb', 'Dm', 'A', 'Dm', 'Bb', 'F', 'C', 'Dm', 'Gm', 'Bb', 'A', 'Dm', 'Bb', 'F', 'C',
        'Gm', 'A', 'Dm', 'Bb', 'Dm', 'F', 'C', 'A', 'Dm', 'A']
assert len(PROG) == 26
ev = []
def N_(t, inst, p, d, v, pan=0.0): ev.append((t, inst, p, d, v, pan))
for b, ch in enumerate(PROG):
    t0 = b * BAR
    root = CH[ch][0]; minor = ch.endswith('m')
    soft = b in (0, 25)                                  # the seam bars stay light, so the loop is invisible
    big = t0 >= ACC0 - .01 and b <= 22
    steps = [0, 0, 3 if minor else 4, 0, 7, 0, 2, 3 if minor else 4]
    for k in range(8):
        tt = t0 + k * E8; p = root + steps[k] - 12 * (root > 47)
        if soft:
            if k % 2 == 0: N_(tt, 'cellos_pizz', p, E8 * 1.5, .5 if k == 0 else .38, -.25)
        else:
            N_(tt, 'cellos_spic', p, E8 * .9, .6 if k % 4 == 0 else .46, -.3)
            N_(tt, 'bassoon_stac', p, E8 * .8, .42, .25)
            if big and k % 2 == 0: N_(tt, 'snare', None, .1, .22, .15)
    for i, m in enumerate(CH[ch]):
        N_(t0, 'violas' if i else 'cellos', m + (12 if i else 0), BAR * .98, .24 if soft else .32, (-.4, .1, .4)[i])
    if big: N_(t0, 'violins', CH[ch][2] + 24, BAR * .98, .3, .35)
    if not soft and b % 2 == 0: N_(t0, 'tuba_stac', root - 12, BEAT * .6, .5, 0)
# horn motif on the two big "CODE" hits
for tc in (11.62, 20.56):
    for i, (dt, m) in enumerate([(0, 62), (E8, 65), (BEAT, 69), (BEAT * 2, 67)]): N_(tc + dt, 'horn', m, BEAT * (1.6 if i == 3 else .7), .55, .1)
# trumpets on SABIHIN and on the zero
for tc in (22.96, 37.2):
    for i, m in enumerate([65, 69, 72]): N_(tc + i * E8, 'trumpet_stac', m, E8 * .9, .5, .2)
# xylophone: one rising note per montage cut; per window in "bibig / captions / cuts"
SC = [62, 64, 65, 67, 69, 70, 72, 74, 76, 77, 79]
for i, e in enumerate(evt('stripcut')): N_(e['t'], 'xylophone', SC[i % len(SC)], .3, .55, .3)
for i, tc in enumerate((14.36, 16.94, 17.98)): N_(tc, 'xylophone', SC[i * 2], .3, .55, -.3)
# KWENTO: brass chord + gran cassa; the loop: glockenspiel on "kapareho"
for m in [50, 53, 57, 62]: N_(45.94, 'trombone_stac', m, .4, .65, 0)
N_(45.94, 'timpani', 'D3', .6, .65, 0); N_(45.94, 'gran_cassa', None, 1.2, .55, 0)
N_(48.16, 'glockenspiel', 'A5', 1.2, .4, .2); N_(48.72, 'glockenspiel', 'D6', 1.2, .35, -.2)
N_(49.62, 'tubular_bells', 'D5', 2.5, .35, -.2)
music = S.render(ev, (N + PAD) / SR, master=False)
music = S.room(music, size=.45, mix=.18)
music[:PAD] += music[N:N + PAD]; music = music[:N]

# ---------------------------------------------------------------- foley
fol = np.zeros((N + PAD, 2))
def clank(f, v):
    d = .35; tt = t_(d); x = sum(np.sin(2 * np.pi * f * r * tt) * np.exp(-tt / (.08 / r)) for r in (1, 2.76, 5.4))
    return x * v * .35
def scrub(d, v):
    x = bp(noise(d), 900, 4200) * (.6 + .4 * np.sin(2 * np.pi * 14 * t_(d))); return x * np.sin(np.pi * t_(d) / d) ** .5 * v * .25
def rustle(v): d = .4; return bp(noise(d), 1500, 7000) * env_exp(d, .09) * v * .3
def keys(d, v):   # quick typing: a burst of soft clicks
    out = np.zeros(int(d * SR)); k = 0
    while k * .055 < d - .03:
        c = sfx.click(1.6 + .3 * np.sin(k * 2.3), .25)[:len(out) - int(k * .055 * SR)]; s = int(k * .055 * SR); out[s:s + len(c)] += c; k += 1
    return out * v
def render_hum(d, v): x = bp(noise(d), 400, 2500) * (.5 + .5 * t_(d) / d); return x * np.sin(np.pi * t_(d) / d) ** .5 * v * .12
for e in EV:
    k, t, gv = e['type'], e['t'], e.get('g', .7)
    if k == 'slam': add(fol, sfx.thump(.9 * gv, 62), t); add(fol, clank(180, .5 * gv), t + .01, 1, .1)
    elif k == 'stamp': add(fol, sfx.thump(.6 * gv, 95), t); add(fol, sfx.clack(.8, .5 * gv), t, 1, -.1)
    elif k == 'cut': add(fol, sfx.click(.8, .3), t)
    elif k in ('wipe', 'whip'): add(fol, sfx.whoosh(.32, .45), t, 1, .2)
    elif k == 'marker': add(fol, scrub(e.get('d', .4), 1), t, 1, .15)
    elif k == 'paper': add(fol, rustle(.8), t, 1, -.2)
    elif k == 'type': add(fol, keys(.5, .8 * gv / .7), t, 1, -.15)
    elif k == 'stripcut': add(fol, sfx.click(1.1, .25), t)
    elif k == 'hop': add(fol, sfx.whoosh(.15, .15), t, 1, -.1)
    elif k == 'land': add(fol, sfx.step(.35), t, 1, -.1)
    elif k == 'morph': add(fol, sfx.whoosh(.4, .3), t, 1, 0); add(fol, sfx.ding(.18), t + .35, 1, .2)
    elif k == 'grow': add(fol, sfx.pop(.4), t + .4, 1, .2); add(fol, sfx.whoosh(.4, .2), t, 1, .2)
    elif k == 'shutter': add(fol, sfx.clack(1.4, .5), t); add(fol, sfx.click(1.8, .3), t + .04)
    elif k == 'render': add(fol, render_hum(e.get('d', .7), 1), t); add(fol, sfx.ding(.25), t + e.get('d', .7), 1, .1)
    elif k == 'ding': add(fol, sfx.ding(.2), t, 1, .2)
fol[:PAD] += fol[N:N + PAD]; fol = fol[:N]
room = lp(sfx.brown(DUR), 900) * .01; fol[:, 0] += room[:N]; fol[:, 1] += room[:N]

# ---------------------------------------------------------------- voice (phrase-levelled to the opening, seam word matched)
v, sr = sf.read(os.path.join(HERE, 'voice', 'voice.wav'), dtype='float32')
if v.ndim > 1: v = v.mean(axis=1)
assert sr == SR, f'voice must be {SR} Hz'
W_ = json.load(open(os.path.join(HERE, 'voice', 'words.json'), encoding='utf-8'))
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
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
sf.write(os.path.join(HERE, 'out', 'mix.wav'), mix.astype(np.float32), SR, subtype='PCM_24')
print(f'mix.wav {DUR:.2f}s, {60 / BEAT:.2f} BPM, music gain {mus_gain:.3f}')
open(os.path.join(HERE, 'CREDITS-instruments.txt'), 'w', encoding='utf-8').write('\n'.join(S.credits(sorted({e[1] for e in ev}))))
