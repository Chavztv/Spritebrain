"""Voice + ducked bed + a few effects on real picture moments. Writes assets/mix-music.wav."""
import json, subprocess
import numpy as np, soundfile as sf
from scipy import ndimage as ndi
SR, D = 48000, 64.5; N = int(D * SR)
words = json.load(open('analysis/voice.whisper.json'))['words']
def at(t, n=0): return [x['start'] for x in words if x['text'].lower().strip(',.!?') == t][n]
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'source/voice-tight.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
voice = np.zeros(N); voice[:min(N, len(v))] = v[:N]
bed, _ = sf.read('assets/bed.wav'); bed = bed[:N]
env = ndi.gaussian_filter1d(ndi.maximum_filter1d(np.abs(voice), int(.12 * SR)), int(.05 * SR))
talk = np.clip(env / (np.percentile(env[env > 1e-3], 50) * .4), 0, 1)
duck = 10 ** (-(5.0 * talk) / 20)                       # bed dips 5 dB while he talks
stereo = np.column_stack([voice, voice])
def speech_db(a): return 20 * np.log10(np.sqrt((a[talk > .8] ** 2).mean()) + 1e-9)
g = speech_db(stereo) - 13 - speech_db(bed * duck[:, None])  # bed about 13 dB under voice while talking
mix = stereo + bed * duck[:, None] * 10 ** (g / 20)
CUES = [('key', at('slash', 0), -8, 'command types'), ('item', at('una'), -14, 'step 1'), ('no', at('pinakamalaking'), -14, 'leak found'), ('ok', at('dapat'), -19, 'one change'),
        ('key', at('slash', 1), -8, 'command types'), ('item', at('nasa'), -14, 'step 2'), ('ok', at('buong'), -19, 'script appears'),
        ('key', at('slash', 2), -8, 'command types'), ('item', at('susunod'), -14, 'step 3'), ('no', at('walang', 0), -14, 'no image'),
        ('key', at('slash', 3), -8, 'command types'), ('item', at('narecord'), -14, 'step 4'), ('ok', at('retakes'), -19, 'cut list done'),
        ('no', at('ngayon'), -12, 'the catch'), ('ok', at('basahin'), -19, 'last check'), ('close', at('basta'), -14, 'outro')]
out = []
for name, t, gdb, why in CUES:
    y, sr = sf.read(f'assets/sfx-{name}.wav', always_2d=True); assert sr == SR
    if y.shape[1] == 1: y = np.repeat(y, 2, 1)
    a = int(t * SR); e = min(N, a + len(y)); mix[a:e] += y[:e - a] * 10 ** (gdb / 20)
    out.append(dict(sound=name, time=round(t, 3), gain_db=gdb, why=why))
json.dump(out, open('assets/sfx-cues.json', 'w'), indent=1)
sf.write('assets/mix-raw.wav', mix / max(1, np.abs(mix).max() / .98), SR, subtype='FLOAT')
print('bed gain', round(g, 1))
