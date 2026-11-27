"""Subtitle file for upload. Run from the project folder. Reads the caption groups in assets/plan.json, so spelling matches the video.
Joins short groups into readable lines and writes renders/captions.srt. usage: python make_srt.py"""
import json
from pathlib import Path

MAX_CHARS, MAX_SECONDS = 42, 5.0
caps = json.load(open('assets/plan.json', encoding='utf8'))['captions']


def stamp(t):
    ms = round(t * 1000)
    return f'{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}'


cues = []
for c in caps:
    start, end = c['words'][0]['start'], c['words'][-1]['end']
    last = cues[-1] if cues else None
    if last and not last['text'].endswith(('.', '?', '!')) and len(last['text']) + 1 + len(c['display']) <= MAX_CHARS and end - last['start'] <= MAX_SECONDS:
        last['text'] += ' ' + c['display']
        last['end'] = end
    else:
        cues.append({'start': start, 'end': end, 'text': c['display']})
for a, b in zip(cues, cues[1:]):
    a['end'] = min(max(a['end'], a['start'] + 1.0), b['start'])  # at least a second on screen, never overlapping

Path('renders').mkdir(exist_ok=True)
lines = [f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}\n" for i, c in enumerate(cues, 1)]
Path('renders/captions.srt').write_text('\n'.join(lines), encoding='utf8')
print('cues', len(cues), 'longest', max(len(c['text']) for c in cues), 'chars')
