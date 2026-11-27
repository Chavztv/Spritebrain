"""YT-002 voice prep: script spelling + Whisper word times -> voice/words.json, padded voice.wav, meta.json, mouth.json.

    python prep_voice.py
Whisper mishears names (Shazeer, LaMDA, Character.AI), so every caption word comes from the approved script; Whisper only
gives the times (difflib alignment; script words Whisper missed get times spread between their neighbours)."""
import difflib, json, os, re, subprocess, sys, wave

HERE = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(HERE, 'voice')
SRC = os.path.join(HERE, '..', '..', '..', 'next-videos', 'yt-002-ai-graveyard')
PAD, TAIL = 1.0, 3.0                       # s of silence before / after the voice

def norm(w): return re.sub(r'[^a-z0-9]', '', w.lower())

script = (open(os.path.join(SRC, 'voice-part1.txt'), encoding='utf-8').read() + '\n\n' +
          open(os.path.join(SRC, 'voice-part2.txt'), encoding='utf-8').read()).split()
wh = json.load(open(os.path.join(SRC, 'voice', 'words.json'), encoding='utf-8'))
a, b = [norm(w) for w in script], [norm(w['word']) for w in wh]
times = [None] * len(script)
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if tag == 'equal':
        for k in range(i2 - i1): times[i1 + k] = (wh[j1 + k]['start'], wh[j1 + k]['end'])
    elif tag == 'replace' and j2 > j1:     # e.g. "Character.AI" vs "character" "AI": share the span
        s0, s1 = wh[j1]['start'], wh[j2 - 1]['end']; n = i2 - i1
        for k in range(n): times[i1 + k] = (s0 + (s1 - s0) * k / n, s0 + (s1 - s0) * (k + 1) / n)
# fill gaps (inserted script words) between known neighbours
for i, tm in enumerate(times):
    if tm: continue
    j = i
    while j < len(times) and not times[j]: j += 1
    s0 = times[i - 1][1] if i else 0.0
    s1 = times[j][0] if j < len(times) else s0 + .3 * (j - i)
    n = j - i
    for k in range(n): times[i + k] = (s0 + (s1 - s0) * k / n, s0 + (s1 - s0) * (k + 1) / n)
matched = sum(1 for tag, i1, i2, *_ in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if tag == 'equal' for _ in range(i2 - i1))
print(f'script words {len(script)}, whisper words {len(wh)}, exact matches {matched} ({matched / len(script):.0%})')
assert matched / len(script) > .9, 'alignment too weak: check the voice files'
words = [{'word': w, 'start': round(s + PAD, 3), 'end': round(e + PAD, 3)} for w, (s, e) in zip(script, times)]
assert all(words[i]['start'] <= words[i + 1]['start'] + 1e-6 for i in range(len(words) - 1)), 'times not in order'
os.makedirs(V, exist_ok=True)
json.dump(words, open(os.path.join(V, 'words.json'), 'w', encoding='utf-8'), indent=0, ensure_ascii=False)

src = os.path.join(SRC, 'voice', 'yt002-voice-full.mp3'); out = os.path.join(V, 'voice.wav')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-af', f'adelay={int(PAD * 1000)}:all=1,apad=pad_dur={TAIL}',
                '-ar', '48000', '-ac', '1', out], check=True)
with wave.open(out) as w: dur = w.getnframes() / w.getframerate()
json.dump({'pad': PAD, 'dur': round(dur, 3)}, open(os.path.join(V, 'meta.json'), 'w'))
print('voice.wav', round(dur, 2), 's')
# English lip-sync = Rhubarb (listens to the audio; script text helps) -> tools/english_lipsync.py (Teng's mouth rules)
TOOLS = os.path.join(HERE, '..', '..', '..', 'tools')
open(os.path.join(V, 'dialog.txt'), 'w', encoding='utf-8').write(' '.join(script))
subprocess.run([os.path.join(TOOLS, 'rhubarb', 'Rhubarb-Lip-Sync-1.14.0-Windows', 'rhubarb.exe'), '-r', 'pocketSphinx', '-d', os.path.join(V, 'dialog.txt'),
                '-f', 'json', '--extendedShapes', 'GHX', '-o', os.path.join(V, 'rhubarb.json'), out], check=True)
subprocess.run([sys.executable, os.path.join(TOOLS, 'english_lipsync.py'), os.path.join(V, 'rhubarb.json'), os.path.join(V, 'mouth.json')], check=True)
