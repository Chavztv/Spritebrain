"""Taglish lip-sync for Chavz (Teng's rule 2026-11-12: the mouth follows every word letter by letter and closes at the end).

    python tools/taglish_lipsync.py <timing.json> <out mouth-cues.json> [--wav voice.wav] [--lead 0.05]
                                    [--silence-db -30] [--loud-db -4 to allow the wide ah]
    python tools/taglish_lipsync.py --test

timing.json = EITHER ElevenLabs chars.json from tools/eleven_tts_timestamps.py (exact per-character times, preferred)
              OR whisper words.json [{word, start, end}] (fallback: letter times are guessed inside each word).
Output = {"mouthCues": [{start, end, value}]}, value = a library mouth (character/library/faces/mouth-*.png).

Rules:
- letters → mouths: m b p → mbp · a → mid (wide ah never by default; only with --loud-db) · e → small · i y s z → small (ee = Smile B looks like smiling, not talking: Teng 2026-11-12) · o → oh
  · u w → oo · f v → fv · l → l · other consonants → small
- sounds of two letters are ONE mouth: ng → small, sh ch ts → small, th → small
- silent final e of English words (make, time, love) gets no mouth of its own
- audio gate (--wav): every 30 fps frame, the voice RMS is measured; below the silence level → rest (closed), so the
  mouth never flaps in pauses. Levels are dB relative to the voice's own loud level (95th percentile of voiced frames).
- visual lead: the picture shows the mouth of the sound LEAD s later (lips form just before the sound)
- every shape lasts ≥ 2 frames (mbp may be 1: lips must close), word gaps < GAP s hold the shape
"""
import json, math, os, re, sys, wave
import numpy as np

FPS, GAP = 30, 0.06
SHAPE = {**{c: 'mbp' for c in 'mbp'}, 'a': 'A', 'e': 'small', **{c: 'small' for c in 'iysz'}, 'o': 'oh',
         **{c: 'oo' for c in 'uw'}, **{c: 'fv' for c in 'fv'}, 'l': 'small'}   # no 'l' mouth: its tongue-out image looked wrong (Teng 2026-11-12)
DIGRAPH = {'ng': 'small', 'sh': 'small', 'ch': 'small', 'ts': 'small', 'th': 'small'}
VOWEL = set('aeiou')
LIB_FACES = os.path.join(os.path.dirname(__file__), '..', 'character', 'library', 'faces')
# shortcut: until a softer mouth-mid.png exists in the library, a normal "a" uses 'small'; add the image → used automatically
MID = 'mid' if os.path.exists(os.path.join(LIB_FACES, 'mouth-mid.png')) else 'small'
# English words with a silent final e that Taglish scripts use; words with c f j q v x z are treated as English anyway.
# Tagalog words like kape, pare, bote, sine keep their e (they are not in this list and have none of those letters).
ENGLISH_E = set('make take made time like life line name game same save sure here there where more before come some '
                'one done gone home whole those these use type site note code file mode rate state late hate gave '
                'give live love move nice voice place space face race case smile style while white write quote'.split())

def silent_e(w):
    return len(w) >= 3 and w.endswith('e') and w[-2] not in VOWEL and \
        (w in ENGLISH_E or (re.search('[cfjqvxz]', w) and any(c in VOWEL for c in w[:-2])))

def units(word):
    """word → [(shape, n_chars, weight)]; digraphs are one unit, a silent final e joins the unit before it"""
    w = word.lower().replace('ñ', 'n')
    drop_e = silent_e(w)
    out, i = [], 0
    while i < len(w):
        if drop_e and i == len(w) - 1 and out:
            s, n, wt = out[-1]; out[-1] = (s, n + 1, wt); break
        if w[i:i + 2] in DIGRAPH:
            out.append((DIGRAPH[w[i:i + 2]], 2, 1)); i += 2; continue
        c = w[i]; out.append((SHAPE.get(c, 'small'), 1, 2 if c in VOWEL else 1)); i += 1
    return out

def timed_from_chars(al):
    """ElevenLabs alignment → [(start, end, shape)] using each character's own time"""
    ch, s, e = al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']
    res, i = [], 0
    while i < len(ch):
        if not ch[i].isalpha(): i += 1; continue
        j = i
        while j < len(ch) and ch[j].isalpha(): j += 1
        k = i
        for shape, n, _ in units(''.join(ch[i:j])):
            res.append([s[k], e[k + n - 1], shape]); k += n
        i = j
    return res

def timed_from_words(words):
    """whisper words → [(start, end, shape)]; letter times split by weight (vowel 2, consonant 1) inside the word"""
    res = []
    for w in words:
        us = units(re.sub(r'[^A-Za-zñÑ]', '', w['word']))
        if not us: continue
        a, b, tot = float(w['start']), float(w['end']), sum(u[2] for u in us); x = a
        for shape, _, wt in us:
            y = x + (b - a) * wt / tot; res.append([x, y, shape]); x = y
    return res

def rms_db(path):
    """function t → voice level in dBFS over one frame (1/FPS s) centred on t"""
    with wave.open(path) as wf:
        assert wf.getsampwidth() == 2, '16-bit WAV expected'
        sr, ch = wf.getframerate(), wf.getnchannels()
        x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
    x = x.reshape(-1, ch).mean(1)
    half = sr // (2 * FPS)
    def at(t):
        c = int(t * sr); seg = x[max(0, c - half):c + half]
        return -120.0 if len(seg) == 0 else 20 * math.log10(math.sqrt(float((seg ** 2).mean())) + 1e-9)
    return at, len(x) / sr

def cues(timed, level=None, dur=None, lead=0.05, silence_db=-30, loud_db=None):
    timed.sort(key=lambda u: u[0])
    for u, v in zip(timed, timed[1:]):                         # tiny gaps between sounds: hold the shape
        if 0 < v[0] - u[1] < GAP: u[1] = v[0]
    end = max(u[1] for u in timed) + .3
    dur = dur or end
    n_frames = math.ceil(dur * FPS)
    if level:
        voiced = [d for d in (level(n / FPS) for n in range(n_frames)) if d > -60]
        ref = float(np.percentile(voiced, 95)) if voiced else -20
        quiet = ref + silence_db
        loud = ref + loud_db if loud_db is not None else 1e9   # wide ah off by default: Teng 2026-11-12, it looks like screaming
    frames, k = [], 0
    for n in range(n_frames):
        ta = n / FPS + lead                                     # the sound this picture is getting ready for
        while k < len(timed) and timed[k][1] <= ta: k += 1
        v = timed[k][2] if k < len(timed) and timed[k][0] <= ta else 'rest'
        d = level(ta) if level else None
        if d is not None and d < quiet: v = 'rest'
        if v == 'A': v = 'ah' if d is not None and d >= loud else MID
        frames.append(v)
    runs = []                                                   # [value, first frame, n frames]
    for n, v in enumerate(frames):
        if runs and runs[-1][0] == v: runs[-1][2] += 1
        else: runs.append([v, n, 1])
    merged = []
    for r in runs:                                              # 1-frame flickers join the shape before (lips may close for 1 frame on m/b/p)
        if merged and r[2] < 2 and r[0] != 'mbp': merged[-1][2] += r[2]
        elif merged and merged[-1][0] == r[0]: merged[-1][2] += r[2]
        else: merged.append(r)
    fl = lambda f: math.floor(f / FPS * 1e4) / 1e4              # round DOWN so frame n always finds its own cue
    return [{'start': fl(f), 'end': fl(f + c), 'value': v} for v, f, c in merged]

def selftest():
    assert units('make')[-1] == ('small', 2, 1), units('make')           # k + silent e = one unit
    assert [u[0] for u in units('kape')] == ['small', 'A', 'mbp', 'small']  # Tagalog e is spoken
    assert [u[0] for u in units('ang')] == ['A', 'small'] and units('ang')[1][1] == 2
    assert units('tsismis')[0] == ('small', 2, 1) and units('shirt')[0] == ('small', 2, 1)
    assert units('love')[-1][1] == 2                                      # v + silent e
    c = cues([[0.0, 0.2, 'A'], [0.2, 0.4, 'mbp']], lead=0.05)
    assert c[0]['value'] == MID and c[0]['start'] == 0 and c[-1]['value'] == 'rest', c
    print('ok')

if __name__ == '__main__':
    if sys.argv[1:] == ['--test']: selftest(); sys.exit()
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('timing'); ap.add_argument('out')
    ap.add_argument('--wav'); ap.add_argument('--lead', type=float, default=0.05)
    ap.add_argument('--silence-db', type=float, default=-30); ap.add_argument('--loud-db', type=float, default=None)
    a = ap.parse_args()
    t = json.load(open(a.timing, encoding='utf-8'))
    if isinstance(t, dict) and 'characters' in t: timed, src = timed_from_chars(t), 'elevenlabs characters'
    else: timed, src = timed_from_words(t['words'] if isinstance(t, dict) else t), 'whisper words (rough)'
    level, dur = rms_db(a.wav) if a.wav else (None, None)
    out = cues(timed, level, dur, a.lead, a.silence_db, a.loud_db)
    json.dump({'mouthCues': out, 'rules': f'taglish letters, timing from {src}, lead {a.lead}s, '
               f'gate {a.silence_db}/{a.loud_db} dB, see tools/taglish_lipsync.py'}, open(a.out, 'w'), indent=0)
    from collections import Counter
    print(len(out), 'cues from', src, '| cues per mouth:', dict(Counter(c['value'] for c in out)))
