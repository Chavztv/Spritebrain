"""chavzloop 002 mix: synthesized score + foley from events.json + the Chavz voice → out/mix.wav
Two resolutions in the music (Living Screencast palette): a hi-fi band (electric piano, bass, tight kit) is the
app's world; a chiptune square voice is pixel Chavz. 24 bars of 4/4 across the whole film, so the score loops on
the bar line exactly like the picture loops on frame 0."""
import json, os, sys
import numpy as np
import soundfile as sf
LIB = os.environ['LIB']; sys.path.insert(0, os.path.join(LIB, 'core', 'audio'))
import sfx
from sfx import SR, t_, env_exp, lp, hp, bp, noise, norm, add, compress, limit

HERE = os.path.dirname(os.path.abspath(__file__))
E = json.load(open(os.path.join(HERE, 'events.json')))
DUR, EV = E['dur'], E['ev']
N = int(round(DUR * SR))
BEAT = DUR / 96; BAR = BEAT * 4
def evt(kind): return [e for e in EV if e['type'] == kind]
T = lambda kind, i=0: evt(kind)[i]['t']

# section times (from events)
DROP = T('drop'); BACK = T('back'); RISE = T('rise'); CHK = evt('check')   # 002: drop on 'Walang pixelated', band back with a crash on 'HD'
BUILD = CHK[0]['t'] - BEAT * 4 if CHK else DUR * .75

music = np.zeros((N, 2)); fol = np.zeros((N, 2))
mid = lambda m: 440 * 2 ** ((m - 69) / 12)

def ep(f, d, v=1.0):        # electric piano: tine + body, soft attack, exponential decay
    tt = t_(d); e = env_exp(d, .55) * np.minimum(1, tt / .004)
    x = np.sin(2 * np.pi * f * tt + 1.2 * np.sin(2 * np.pi * f * 2 * tt) * env_exp(d, .25)) + .25 * np.sin(2 * np.pi * f * 4 * tt) * env_exp(d, .08)
    return x * e * v
def bass(f, d, v=1.0):       # round bass with 2nd/3rd harmonics so it speaks on phone speakers
    tt = t_(d); e = np.minimum(1, tt / .01) * env_exp(d, .35)
    return (np.sin(2 * np.pi * f * tt) + .45 * np.sin(4 * np.pi * f * tt) + .2 * np.sin(6 * np.pi * f * tt)) * e * v
def kick(v=1.0): return sfx.thump(v, 58)
def snare(v=1.0):
    d = .18; return (bp(noise(d), 1500, 6000) * env_exp(d, .05) + np.sin(2 * np.pi * 190 * t_(d)) * env_exp(d, .03) * .5) * v
def hat(v=1.0):
    d = .05; return hp(noise(d), 7000) * env_exp(d, .012) * v
def sq(f, d, v=1.0, duty=.25):  # chiptune square
    tt = t_(d); ph = (f * tt) % 1; x = np.where(ph < duty, 1.0, -1.0) * .5
    return lp(x, 6000) * np.minimum(1, tt / .003) * env_exp(d, d * .6) * v
def pad(fs, d, v=1.0):
    tt = t_(d); x = sum(np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * f * 2.003 * tt) for f in fs)
    return lp(x, 1800) * np.sin(np.pi * np.clip(tt / d, 0, 1)) ** .5 * v

# progression: Fmaj7 Em7 Dm7 Cmaj7 (C major), 4 bars, ×6 = 24 bars
CH = [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]]
ROOT = [41, 40, 38, 36]
for b in range(24):
    t0 = b * BAR; c = b % 4
    in_drop = DROP <= t0 < BACK
    tail = t0 >= RISE - BEAT * .5
    if in_drop or tail:
        add(music, pad([mid(m) for m in CH[c]], BAR + .3, .16 if in_drop else .13), t0, 1.0)
        continue
    # band
    for k, beat in enumerate([0, 1.5, 2, 3.5]):
        add(music, ep(mid(CH[c][k % 4] + 12 * (k == 3)), BEAT * 1.4, .22), t0 + beat * BEAT, 1.0, (-.25, .2, -.1, .25)[k])
    for beat, ni in [(0, 0), (2, 0), (2.5, 7), (3.5, 12)]:
        add(music, bass(mid(ROOT[c] + ni), BEAT * .9, .34), t0 + beat * BEAT, 1.0)
    for beat in [0, 2]: add(music, kick(.55), t0 + beat * BEAT, 1.0)
    for beat in [1, 3]: add(music, snare(.32), t0 + beat * BEAT, 1.0, .1)
    step8 = .5 if t0 >= BUILD else 1.0
    k = 0
    while k < 4: add(music, hat(.16 + .05 * (k % 1 == 0)), t0 + k * BEAT, 1.0, .3); k += step8
# tom fill + crash where the band returns
for i, f in enumerate([140, 120, 100, 85]): add(music, sfx.thump(.5, f), BACK - BEAT + i * BEAT / 4, 1.0, -.3 + i * .2)
add(music, sfx.crash(.35), BACK, 1.0, .2)

# chiptune voice of pixel Chavz: a blip on every jump and landing, arpeggio on each ✓, rising line into the loop
SCALE = [72, 74, 76, 79, 81, 84]
for i, e in enumerate(evt('jump')): add(music, sq(mid(SCALE[i % 6]), .09, .28), e['t'], 1.0, .15)
for i, e in enumerate(evt('land')): add(music, sq(mid(SCALE[(i + 2) % 6] - 12), .07, .22 * e.get('v', .6) + .08), e['t'], 1.0, -.15)
for e in CHK:
    for j, m in enumerate([76, 79, 84]): add(music, sq(mid(m + 2 * e['n']), .08, .25), e['t'] + j * .06, 1.0, .2)
for j in range(int((DUR - RISE) / (BEAT / 2))):
    add(music, sq(mid(60 + j * 2), BEAT * .45, .1 + .12 * j / 12), RISE + j * BEAT / 2, 1.0, .1)

# foley
eight = lambda f0, f1, d, v: lp(np.where(((np.cumsum(np.linspace(f0, f1, int(d * SR))) / SR) % 1) < .5, 1.0, -1.0) * .4, 5000) * env_exp(d, d * .5) * v
for e in EV:
    k, t = e['type'], e['t']
    if k == 'click': add(fol, sfx.click(1.0, .5), t, 1.0, .1)
    elif k == 'key': add(fol, sfx.clack(1.0 + (int(t * 1000) % 7) * .02, .3 * e.get('v', .7)), t, 1.0, .05)
    elif k == 'enter': add(fol, sfx.clack(.85, .45), t, 1.0)
    elif k == 'whip': add(fol, sfx.whoosh(e.get('d', .5) * .9, .45), t - .1, 1.0, .3)
    elif k == 'jump': add(fol, eight(300, 900, .12, .18), t, 1.0, -.1)
    elif k == 'land': add(fol, eight(500, 140, .09, .16 * e.get('v', .6) + .06), t, 1.0, -.1)
    elif k == 'step': add(fol, eight(900, 700, .025, .05), t, 1.0, -.1)
    elif k == 'stamp': add(fol, sfx.thump(.5, 90) + np.pad(sfx.click(.8, .3), (0, max(0, len(sfx.thump(.5, 90)) - len(sfx.click(.8, .3)))))[:len(sfx.thump(.5, 90))], t, 1.0)
    elif k == 'pop': add(fol, sfx.pop(.35), t, 1.0, .2)
    elif k == 'ding': add(fol, sfx.ding(.3), t, 1.0, .2)
    elif k == 'tick': add(fol, sfx.step(.12), t, 1.0, .25)
    elif k == 'count':
        for j in range(14): add(fol, sfx.step(.15), t + j * .065, 1.0, .2)
    elif k == 'shh': add(fol, lp(noise(.35), 3500) * np.sin(np.pi * t_(.35) / .35) * .12, t, 1.0)
    elif k == 'toast': add(fol, sfx.pop(.3) , t, 1.0, -.2); add(fol, sfx.ding(.18), t + .05, 1.0, -.2)
    elif k == 'send': add(fol, sfx.whoosh(.25, .3), t, 1.0, .3)
    elif k == 'rise':
        pass   # Teng (2026-11-10): no outro "woooosh" under the final push-in
# room tone: continuous, level, so the loop seam is inaudible
room = lp(sfx.brown(DUR), 900) * .012
fol[:, 0] += room[:N]; fol[:, 1] += room[:N]

# voice: compress, place at 0, duck the music under it
v, sr = sf.read(os.path.join(HERE, 'voice', 'voice.wav'), dtype='float32')
if v.ndim > 1: v = v.mean(axis=1)
assert sr == SR, f'voice must be {SR} Hz'

# LOOP LEVELLING: the take trails off at the end ("…kasi" was ~2 dB softer than "Lahat ng reel ko").
# Level every phrase (words split at pauses > 0.25 s) to the loudness of the OPENING phrase, so the voice
# at the loop seam ("kasi —" → "Lahat…") is the same level. Gain changes ride in the pauses (40 ms ramps).
W_ = json.load(open(os.path.join(HERE, 'voice', 'words.json')))
phr, cur = [], [W_[0]]
for a, b in zip(W_, W_[1:]):
    if b['start'] - a['end'] > .25: phr.append(cur); cur = [b]
    else: cur.append(b)
phr.append(cur)
def prms(x):
    x = x[np.abs(x) > .02 * np.abs(v).max()]                     # active samples only
    return np.sqrt(np.mean(x ** 2)) if len(x) else 0
ref = prms(v[int(phr[0][0]['start'] * SR):int(phr[0][-1]['end'] * SR)])
gain = np.ones(len(v)); marks = []
for p in phr:
    a, b = int(max(0, p[0]['start'] - .05) * SR), int(min(len(v) / SR, p[-1]['end'] + .12) * SR)
    r = prms(v[a:b]); g = float(np.clip(ref / r, .7, 1.8)) if r else 1.0
    gain[a:b] = g; marks.append((p[0]['word'], round(20 * np.log10(g), 1)))
# the last word ("kasi") meets the first word ("Lahat") at the seam: match those two exactly
lw, fw = W_[-1], W_[0]
la, lb = int(lw['start'] * SR), int(min(len(v) / SR, lw['end'] + .12) * SR)
fr = prms(v[int(fw['start'] * SR):int(fw['end'] * SR)]); lr = prms(v[la:lb] * gain[la:lb])
if lr: gain[la:lb] *= float(np.clip(fr / lr, .7, 3.2))   # the seam word may need a bigger lift (it was nearly whispered)
ramp = int(.04 * SR); gain = np.convolve(np.pad(gain, ramp, mode='edge'), np.ones(ramp) / ramp, 'same')[ramp:-ramp]
v = v * gain
print('phrase levelling (dB):', ' '.join(f'{w}{g:+}' for w, g in marks))
v = compress(norm(v, .9), thr=.2, ratio=3.0)[:N]
vb = np.zeros(N); vb[:len(v)] = v
def _lv(a, b):
    s = vb[int(a * SR):int(b * SR)]; s = s[np.abs(s) > .02]; return 20 * np.log10(np.sqrt(np.mean(s ** 2)))
_lw = W_[-1]; print(f'voice only: first word {_lv(W_[0]["start"], W_[0]["end"]):.1f} dB | last word {_lv(_lw["start"], _lw["end"] + .1):.1f} dB')
win = int(.08 * SR); envv = np.sqrt(np.convolve(vb ** 2, np.ones(win) / win, 'same'))
duck = 1 - .55 * np.clip(envv / (envv.max() * .25 + 1e-9), 0, 1)
duck = np.convolve(duck, np.ones(int(.15 * SR)) / int(.15 * SR), 'same')
music *= duck[:, None]

def rms(x): return np.sqrt(np.mean(x ** 2) + 1e-12)
mus_gain = (rms(vb[vb != 0]) / 10 ** (10 / 20)) / rms(music[music != 0])   # voice ~10 dB above the music
mix = music * mus_gain + fol * .9 + np.stack([vb, vb], 1)
mix = np.stack([compress(mix[:, 0], thr=.18, ratio=3.0), compress(mix[:, 1], thr=.18, ratio=3.0)], 1)
mix = mix * (.7 / (np.abs(mix).max() + 1e-9))
mix = limit(mix * 2.6, .7)          # +8 dB into a -3 dBFS limiter: tames the click/chip transients so loudnorm can reach -14 LUFS
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
sf.write(os.path.join(HERE, 'out', 'mix.wav'), mix.astype(np.float32), SR, subtype='PCM_24')
print(f'mix.wav {DUR:.2f}s, beat {BEAT:.3f}s ({60 / BEAT:.2f} BPM), music gain {mus_gain:.3f}')
