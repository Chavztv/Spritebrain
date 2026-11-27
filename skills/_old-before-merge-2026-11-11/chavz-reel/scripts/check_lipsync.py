"""Lip-sync gate. Run from the project folder before sending any draft.
usage: python check_lipsync.py <voice> <draft.mp4> [--clip assets/lipsync-sprite.mp4] [--words analysis/voice.whisper.json]
Needs <clip>.mouth.json, written by make_talk.py --words. Exits 1 if a check fails.
Writes analysis/lipsync-sheet.png, one labelled frame per sampled word, which must be looked at. Passing does not prove it looks right to a person."""
import argparse, json, re, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
from word_visemes import PRON, letters

ap = argparse.ArgumentParser()
ap.add_argument('voice'); ap.add_argument('draft')
ap.add_argument('--clip', default='assets/lipsync-sprite.mp4'); ap.add_argument('--words', default='analysis/voice.whisper.json')
a = ap.parse_args()
FPS, results = 30, []
def report(name, ok, detail, warn=False):
    results.append(ok or warn)
    print(f"{'PASS' if ok else 'WARN' if warn else 'FAIL'}  {name}: {detail}")
def audio(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a:0', '-af', 'aresample=async=1:first_pts=0', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
def env(x, h):
    n = len(x) // h
    return np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1))

voice = audio(a.voice)
mouth_file = Path(a.clip).with_suffix('.mouth.json')
if not mouth_file.exists():
    print(f'FAIL  mouth data: {mouth_file} is missing. Run make_talk.py with --words.'); sys.exit(1)
shapes = json.load(open(mouth_file))
words = [w for w in json.load(open(a.words, encoding='utf8'))['words'] if letters(w['text'])]

# 0. The draft must be built from this clip, and the mouth data from the same run.
clip_t, mouth_t, draft_t = Path(a.clip).stat().st_mtime, mouth_file.stat().st_mtime, Path(a.draft).stat().st_mtime
report('files belong together', abs(clip_t - mouth_t) < 300 and draft_t >= clip_t - 1, 'draft is newer than the talking clip, and the mouth data came from the same run')

# 1. Sound timing: the draft's audio must sit on the voice used for the mouth.
v, d = env(voice, 160), env(audio(a.draft), 160)
n = min(len(v), len(d)); v0 = (v[:n] - v[:n].mean()) / v[:n].std(); d0 = (d[:n] - d[:n].mean()) / d[:n].std()
lag = max(range(-60, 61), key=lambda l: (v0[max(0, l):n + min(0, l)] * d0[max(0, -l):n + min(0, -l)]).mean()) * 10
report('sound timing', abs(lag) <= 20, f'{lag} ms against the voice (limit 20 ms)')

# 2. Length: the clip must cover the voice.
report('clip length', len(shapes) / FPS >= len(voice) / 16000 - .05, f'mouth {len(shapes) / FPS:.2f} s, voice {len(voice) / 16000:.2f} s')

# 3. Every word must move the mouth.
def span(w): return shapes[max(0, int(w['start'] * FPS)):max(int(w['start'] * FPS) + 1, int(np.ceil(w['end'] * FPS)))]
still = [w['text'] for w in words if not set(span(w)) - {'rest'}]
report('words move the mouth', not still, f'{len(words) - len(still)} of {len(words)}' + (f', still on: {still[:8]}' if still else ''))

# 4. Mouth must be quiet in silence and active in speech.
e = env(voice, 16000 // FPS); m = min(len(e), len(shapes)); lv = e[:m] / (np.percentile(e[:m], 95) + 1e-9)
talking = np.array([s not in ('rest', 'closed') for s in shapes[:m]])
quiet, loud = lv < .03, lv > .2
open_in_silence = float(talking[quiet].mean()) if quiet.any() else 0
shut_in_speech = float((~talking[loud]).mean()) if loud.any() else 0
report('still in silence', open_in_silence <= .20, f'{open_in_silence:.0%} of silent frames show a talking mouth (limit 20%; the user-approved draft measured 17%)')
report('active in speech', shut_in_speech <= .12, f'{shut_in_speech:.0%} of loud frames are shut (limit 12%)')

# 5. Lip closures and round vowels must appear on the words that need them.
needs = {'closed': 'mbp', 'round': 'ou', 'open': 'a', 'wide': 'iy'}
for shape, chars in needs.items():
    want = [w for w in words if any(c in letters(w['text']) for c in chars)]
    hit = [w for w in want if shape in span(w)]
    share = len(hit) / max(1, len(want))
    miss = [w['text'] for w in want if shape not in span(w)][:6]
    limit = .6 if shape != 'wide' else .5
    report(f'{shape} shape on its words', share >= limit, f'{len(hit)} of {len(want)} (limit {limit:.0%})' + (f', missing: {miss}' if share < limit else ''))

# 6. Jumpiness.
changes = sum(x != y for x, y in zip(shapes, shapes[1:])) / (len(shapes) / FPS)
flicker = sum(shapes[i - 1] == shapes[i + 1] != shapes[i] and shapes[i] != 'closed' for i in range(1, len(shapes) - 1))
report('not jumpy', changes <= 14, f'{changes:.1f} changes a second (limit 14), {flicker} one-frame flickers', warn=True)

# 7. English words that may need a spoken spelling.
unknown = sorted({re.sub(r'[^a-z]', '', w['text'].lower()) for w in words if re.search(r'[cfjqvxz]|th', re.sub(r'[^a-z]', '', w['text'].lower())) and re.sub(r'[^a-z]', '', w['text'].lower()) not in PRON})
report('spoken spellings', not unknown, 'all listed' if not unknown else f'add to PRON in word_visemes.py: {unknown}', warn=True)

# 8. Labelled frames for a person or Claude to look at.
order = [w for w in words if len(letters(w['text'])) >= 3]
pick = [order[int(i)] for i in np.linspace(0, len(order) - 1, min(12, len(order)))]
W2, H2 = 280, 220
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', a.clip, '-vf', f'crop=420:330:168:520,scale={W2}:{H2}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
clip = np.frombuffer(raw, np.uint8).reshape(-1, H2, W2, 3)
tiles = []
for w in pick:
    k = min(len(clip) - 1, int((w['start'] + w['end']) / 2 * FPS))
    t = Image.new('RGB', (W2, H2 + 26), 'white'); t.paste(Image.fromarray(clip[k]), (0, 26))
    ImageDraw.Draw(t).text((6, 7), f"{k / FPS:.2f}s {w['text']} -> {shapes[min(len(shapes) - 1, k)]}", fill='black'); tiles.append(t)
# The picture must really show the planned mouth: frames planned as the same shape should look alike.
g = clip[:, 95:190, 70:210].mean(-1)
means = {sh: g[[i for i in range(min(len(g), len(shapes))) if shapes[i] == sh]].mean(0) for sh in set(shapes)}
names = list(means); dist = np.stack([np.abs(g - means[n]).mean((1, 2)) for n in names], 1)
guess = [names[i] for i in dist.argmin(1)]
match = float(np.mean([x == y for x, y in zip(guess, shapes)]))
report('picture shows the planned mouth', match >= .85, f'{match:.0%} of frames (limit 85%)')
sheet = Image.new('RGB', (280 * 6, tiles[0].height * ((len(tiles) + 5) // 6)), 'white')
for i, t in enumerate(tiles):
    sheet.paste(t, ((i % 6) * 280, (i // 6) * tiles[0].height))
Path('analysis').mkdir(exist_ok=True); sheet.save('analysis/lipsync-sheet.png')
ok = all(results)
print('\nRESULT:', 'PASS. Look at analysis/lipsync-sheet.png, then ask the user to watch with sound.' if ok else 'FAIL. Fix this before sending the draft.')
sys.exit(0 if ok else 1)
