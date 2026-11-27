"""Chavz voice from ElevenLabs WITH character timestamps (for exact lip-sync).

    python tools/eleven_tts_timestamps.py <script.txt> <out_dir>            # dry run: shows length, spends nothing
    python tools/eleven_tts_timestamps.py <script.txt> <out_dir> --yes      # PAID: makes the voice

Calls POST /v1/text-to-speech/{voice_id}/with-timestamps. Writes:
  <out_dir>/voice.wav   48 kHz 16-bit mono (pcm_48000)
  <out_dir>/chars.json  {"characters": [...], "character_start_times_seconds": [...], "character_end_times_seconds": [...]}
                        = the alignment from the same synthesis (feed it to tools/taglish_lipsync.py)
  <out_dir>/tts-response-meta.json  model, voice, request id, cost headers (no audio, no key)
Needs the env var ELEVENLABS_API_KEY (Teng sets it himself; never written to any file).
Paid step: only run with --yes after Teng approves, then subtract the cost in
F:\\dante\\CLAUDE\\herk-edit-kit\\video-projects\\_chavz-kit\\elevenlabs-credits.json.
"""
import argparse, base64, json, os, sys, urllib.request, urllib.error, wave

VOICE = 'xQBcWvYBG6iJ8RZdy3Jj'   # Chavz (voice/VOICE.md)

ap = argparse.ArgumentParser()
ap.add_argument('script'); ap.add_argument('out_dir')
ap.add_argument('--model', default='eleven_v4')
ap.add_argument('--format', default='pcm_48000', help='pcm_48000 (needs Pro tier) or pcm_44100 / pcm_24000')
ap.add_argument('--stability', type=float, default=None)
ap.add_argument('--yes', action='store_true', help='really call the paid API')
a = ap.parse_args()

text = open(a.script, encoding='utf-8').read().strip()
print(f'{len(text)} characters, model {a.model}, format {a.format}')
if not a.yes:
    sys.exit('dry run: nothing sent. Add --yes to make the voice (paid).')
key = os.environ.get('ELEVENLABS_API_KEY')
if not key:
    sys.exit('set ELEVENLABS_API_KEY first (in your own terminal; do not paste it into chat)')

body = {'text': text, 'model_id': a.model}
if a.stability is not None: body['voice_settings'] = {'stability': a.stability}
url = f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format={a.format}'
req = urllib.request.Request(url, json.dumps(body).encode(), {'xi-api-key': key, 'Content-Type': 'application/json'})
try:
    with urllib.request.urlopen(req, timeout=300) as r:
        res, headers = json.load(r), dict(r.headers)
except urllib.error.HTTPError as e:
    sys.exit(f'ElevenLabs error {e.code}: {e.read().decode(errors="replace")[:600]}')

os.makedirs(a.out_dir, exist_ok=True)
rate = int(a.format.split('_')[1])
with wave.open(os.path.join(a.out_dir, 'voice.wav'), 'wb') as w:       # pcm_* = raw 16-bit little-endian mono
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(base64.b64decode(res['audio_base64']))
al = res.get('alignment') or res.get('normalized_alignment')
assert al and len(al['characters']) == len(al['character_start_times_seconds']), 'no usable alignment in the response'
json.dump(al, open(os.path.join(a.out_dir, 'chars.json'), 'w', encoding='utf-8'), ensure_ascii=False)
meta = {'model': a.model, 'voice': VOICE, 'format': a.format, 'characters': len(text),
        'headers': {k: v for k, v in headers.items() if any(s in k.lower() for s in ('cost', 'character', 'request-id'))}}
json.dump(meta, open(os.path.join(a.out_dir, 'tts-response-meta.json'), 'w'), indent=1)
print('wrote voice.wav + chars.json;', meta['headers'])
