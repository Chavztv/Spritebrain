"""YT-002 mix (copied from YT-001, + Case Drama stingers): documentary score (VSCO 2 CE samples, CC0) + foley from events.json + Chavz voice -> out/mix.wav.
Long form: the score is a quiet bed (A minor, 84 BPM pulse, strings + pizz), a swell on every chapter title,
held low under the voice. Loudness target is set later by the master (YouTube ~ -14 LUFS)."""
import json, os, sys
import numpy as np
import soundfile as sf
LIB = os.environ['LIB']; sys.path.insert(0, os.path.join(LIB, 'core', 'audio'))
import sfx, sampler as S
from sfx import SR, t_, env_exp, lp, hp, bp, noise, norm, add, compress, limit

HERE = os.path.dirname(os.path.abspath(__file__))
E = json.load(open(os.path.join(HERE, 'events.json')))
DUR, EV = E['dur'], E['ev']
N = int(round(DUR * SR))
BEAT = 60 / 84; BAR = BEAT * 4; E8 = BEAT / 2
S.seed(2001)
TITLES = [e['t'] for e in EV if e['type'] == 'whoosh']
STING = [e['t'] for e in EV if e['type'] == 'stinger']   # cliffhanger frames: hit + a beat of near-silence in the score

# ---------------------------------------------------------------- score
CH = {'Am': [45, 48, 52], 'F': [41, 45, 48], 'C': [48, 52, 55], 'G': [43, 47, 50], 'Dm': [50, 53, 57], 'E': [40, 44, 47]}
PROG = ['Am', 'F', 'C', 'G', 'Am', 'F', 'Dm', 'E']
ev = []
def N_(t, inst, p, d, v, pan=0.0): ev.append((t, inst, p, d, v, pan))
nb = int(DUR / BAR) + 1
for b in range(nb):
    t0 = b * BAR; ch = CH[PROG[b % len(PROG)]]; root = ch[0] - 12 * (ch[0] > 47)
    end = t0 > DUR - BAR * 1.5
    for k in range(8):                                   # soft eighth-note pulse
        if k % 2 == 0 or b % 4 in (1, 3): N_(t0 + k * E8, 'cellos_pizz', root + (0, 7, 12, 7)[k % 4], E8 * 1.4, .34 if k == 0 else .24, -.25)
    for i, m in enumerate(ch):
        N_(t0, 'violas' if i else 'cellos', m + (12 if i else 0), BAR * .98, .2, (-.4, .1, .4)[i])
    if b % 2 == 0 and not end: N_(t0, 'harp', ch[2] + 24, BAR, .22, .3)
for tc in TITLES:                                        # chapter swell: timpani + low brass + violins
    N_(tc, 'timpani', 'A2', .8, .55, 0); N_(tc, 'gran_cassa', None, 1.4, .35, 0)
    for m in (57, 64, 69): N_(tc, 'trombone_stac', m - 12, .5, .45, 0)
    N_(tc + .1, 'violins', 76, BAR * 1.5, .3, .35)
for e in EV:
    if e['type'] == 'rise': N_(e['t'] + .9, 'xylophone', 76, .3, .45, .3)
for tc in STING:
    N_(tc, 'timpani', 'A2', 1.2, .7, 0); N_(tc, 'gran_cassa', None, 1.8, .55, 0); N_(tc, 'cellos', 33, .9, .5, 0)
N_(DUR - 2.4, 'tubular_bells', 'A4', 2.4, .3, -.2)
music = S.render(ev, DUR + 3, master=False)
music = S.room(music, size=.5, mix=.2)[:N]
fade = np.ones(N); fl = int(2 * SR); fade[-fl:] = np.linspace(1, 0, fl); music *= fade[:, None]
for tc in STING:   # the bed drops out just before the hit and comes back after ~1 s, so the stinger lands in silence
    a, b = int(max(0, tc - .35) * SR), int(min(DUR, tc + 1.2) * SR); env = np.ones(b - a)
    r = int(.12 * SR); env[:r] = np.linspace(1, .08, r); env[r:-r] = .08; env[-r:] = np.linspace(.08, 1, r)
    hit = int(tc * SR) - a; env[hit:hit + int(1.2 * SR)] = np.maximum(env[hit:hit + int(1.2 * SR)], 0)  # keep
    music[a:b] *= env[:, None]
    m = S.render([(0, 'timpani', 'A2', 1.2, .8, 0), (0, 'gran_cassa', None, 1.8, .6, 0)], 2.0, master=False)
    add_at = int(tc * SR); n = min(len(m), N - add_at); music[add_at:add_at + n] += m[:n]

# ---------------------------------------------------------------- foley
fol = np.zeros((N + int(3 * SR), 2))
def keys(d, v):
    out = np.zeros(int(d * SR)); k = 0
    while k * .055 < d - .03:
        c = sfx.click(1.6 + .3 * np.sin(k * 2.3), .25)[:len(out) - int(k * .055 * SR)]; s = int(k * .055 * SR); out[s:s + len(c)] += c; k += 1
    return out * v
def rise(d, v): x = bp(noise(d), 500, 3000) * (t_(d) / d) ** 2; return x * v * .12
for e in EV:
    k, t, gv = e['type'], e['t'], e.get('g', .7)
    if k == 'slam': add(fol, sfx.thump(.8 * gv, 62), t)
    elif k == 'stamp': add(fol, sfx.thump(.55 * gv, 95), t); add(fol, sfx.clack(.8, .45 * gv), t, 1, -.1)
    elif k == 'cut': add(fol, sfx.whoosh(.22, .18), t - .05, 1, .15)
    elif k == 'whoosh': add(fol, sfx.whoosh(.45, .4), t - .1, 1, 0)
    elif k == 'type': add(fol, keys(e.get('d', .6), .55 * gv / .7), t, 1, -.15)
    elif k == 'rise': add(fol, rise(e.get('d', 1), 1), t, 1, .1)
    elif k == 'stinger': add(fol, sfx.thump(1.0, 45), t); add(fol, sfx.whoosh(.35, .25), t - .35, 1, 0)
fol = fol[:N]

# ---------------------------------------------------------------- voice + ducking
v, sr = sf.read(os.path.join(HERE, 'voice', 'voice.wav'), dtype='float32')
if v.ndim > 1: v = v.mean(axis=1)
assert sr == SR, f'voice must be {SR} Hz'
v = compress(norm(v, .9), thr=.2, ratio=3.0)
vb = np.zeros(N); vb[:min(N, len(v))] = v[:N]
win = int(.1 * SR); envv = np.sqrt(np.convolve(vb ** 2, np.ones(win) / win, 'same'))
duck = 1 - .7 * np.clip(envv / (envv.max() * .2 + 1e-9), 0, 1)
duck = np.convolve(duck, np.ones(int(.25 * SR)) / int(.25 * SR), 'same')
music *= duck[:, None]
def rms(x): return np.sqrt(np.mean(x ** 2) + 1e-12)
mus_gain = (rms(vb[np.abs(vb) > .01]) / 10 ** (16 / 20)) / rms(music[np.abs(music) > 1e-4])   # bed ~16 dB under the voice
mix = music * mus_gain + fol * .7 + np.stack([vb, vb], 1)
mix = np.stack([compress(mix[:, 0], thr=.2, ratio=2.5), compress(mix[:, 1], thr=.2, ratio=2.5)], 1)
mix = limit(mix * (.8 / (np.abs(mix).max() + 1e-9)) * 1.6, .89)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
sf.write(os.path.join(HERE, 'out', 'mix.wav'), mix.astype(np.float32), SR, subtype='PCM_24')
print(f'mix.wav {DUR:.2f}s, music gain {mus_gain:.3f}, {len(TITLES)} episode swells, {len(STING)} stingers')
open(os.path.join(HERE, 'CREDITS-instruments.txt'), 'w', encoding='utf-8').write('\n'.join(S.credits(sorted({e[1] for e in ev}))))
