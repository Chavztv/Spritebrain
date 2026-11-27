"""chavzloop 003 (hologram HUD) mix: synthesized score (saw arp with ping-pong delay, square bass, synth hats/claps,
detuned pads; style hologram-hud §7) + procedural foley from events.json + the Chavz voice -> out/mix.wav.
26 bars; everything that rings past the end wraps to the start, so the audio loops on the bar line like the picture."""
import json, os, sys
import numpy as np
import soundfile as sf
LIB = os.environ['LIB']; sys.path.insert(0, os.path.join(LIB, 'core', 'audio'))
import sfx
from sfx import SR, t_, env_exp, lp, hp, bp, noise, norm, add, compress, limit

HERE = os.path.dirname(os.path.abspath(__file__))
E = json.load(open(os.path.join(HERE, 'events.json')))
DUR, EV = E['dur'], E['ev']
N = int(round(DUR * SR)); PAD = int(6 * SR)
BEAT = DUR / 104; BAR = BEAT * 4; S16 = BEAT / 4
def evt(k): return [e for e in EV if e['type'] == k]
DROP = evt('stripcut')[0]['t']                       # one folder becomes three skills
SQ0, SQ1 = 18.7, 28.3                                # square head: half-time, reading time
rng = np.random.default_rng(2003)

# ---------------------------------------------------------------- score (A minor, cold synths)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def saw(f, d, det=0):
    tt = t_(d); return sum(2 * ((f * (1 + k * det) * tt + rng.random()) % 1) - 1 for k in (-1, 0, 1)) / 3 if det else 2 * ((f * tt) % 1) - 1
def sq(f, d): return np.sign(np.sin(2 * np.pi * f * t_(d)))
def env(d, a=.005, tau=.15):
    tt = t_(d); return np.minimum(tt / a, 1) * np.exp(-tt / tau)
mus = np.zeros((N + PAD, 2))
CH = {'Am': [57, 60, 64], 'F': [53, 57, 60], 'C': [55, 60, 64], 'G': [55, 59, 62], 'Em': [52, 55, 59], 'Dm': [50, 53, 57]}
PROG = (['Am', 'F', 'C', 'G'] * 7)[:26]
for b, ch in enumerate(PROG):
    t0 = b * BAR; notes = CH[ch]; soft = b in (0, 25); half = SQ0 <= t0 < SQ1 - .01; big = t0 >= DROP - .01 and t0 < 46.5
    # pad: detuned saws, every bar
    for m in notes: add(mus, lp(saw(hz(m), BAR, .004), 1100) * np.minimum(t_(BAR) / .25, 1) * .05, t0, 1, (m % 3 - 1) * .4)
    # arp: 16ths over two octaves, scooped for the voice, ping-pong delay
    pat = [0, 1, 2, 3, 2, 1, 0, 2, 1, 3, 2, 0, 1, 2, 3, 1]
    for k in range(16):
        if (soft or half) and k % 2: continue
        m = notes[pat[k] % 3] + 12 * (pat[k] == 3) + 12
        x = hp(lp(saw(hz(m), S16 * 1.6), 3400), 500) * env(S16 * 1.6, .003, .07) * (.07 if soft else .1)
        tt = t0 + k * S16
        add(mus, x, tt, 1, -.2); add(mus, x * .45, tt + S16 * 3, 1, .7); add(mus, x * .22, tt + S16 * 6, 1, -.7)
    # bass: 8ths on the root (quarters in half-time)
    for k in range(8):
        if soft and k % 2: continue
        if half and k % 2: continue
        x = lp(sq(hz(notes[0] - 24), BEAT * .45), 520) * env(BEAT * .45, .004, .2) * .2
        add(mus, x, t0 + k * BEAT / 2, 1, 0)
    if soft: continue
    # drums: kick 1 & 3, claps 2 & 4, offbeat hats (half-time: kick on 1, clap on 3, no hats)
    for k in range(4):
        tt = t0 + k * BEAT
        if k in ((0,) if half else (0, 2)): add(mus, sfx.thump(.55, 55), tt)
        if k == (2 if half else 1) or (not half and k == 3): add(mus, bp(noise(.18), 900, 3200) * env_exp(.18, .035) * .22, tt, 1, .1)
        if not half: add(mus, hp(noise(.05), 7000) * env_exp(.05, .012) * (.12 if big else .08), tt + BEAT / 2, 1, .3)
    if big:   # the build after the drop: 16th hats
        for k in range(16): add(mus, hp(noise(.03), 8000) * env_exp(.03, .008) * .05, t0 + k * S16, 1, -.3)
# the drop: 808 glide + wide saw chord
gl = t_(1.2); f808 = 110 * np.exp(-gl * 1.8) + 41; add(mus, np.sin(2 * np.pi * np.cumsum(f808) / SR) * np.exp(-gl / .5) * .35, DROP)
for m in (57, 64, 69, 72): add(mus, lp(saw(hz(m), 1.4, .006), 2600) * env(1.4, .005, .45) * .07, DROP, 1, (m % 2) * .8 - .4)
music = mus.copy(); music[:PAD] += music[N:N + PAD]; music = music[:N]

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
