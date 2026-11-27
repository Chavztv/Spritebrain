"""Voice + ducked bed + a few effects on real picture moments. Writes assets/mix-music.wav."""
import json, subprocess
import numpy as np, soundfile as sf
from scipy import ndimage as ndi
SR, D = 48000, 29.5; N = int(D * SR)
words = json.load(open('analysis/voice.whisper.json'))['words']
def at(t, n=0): return [x['start'] for x in words if x['text'].strip(',.!?') == t][n]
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
CUES = [('item', at('Number', 0), -14, 'slot 1 lights'), ('item', at('Number', 1), -14, 'slot 2 lights'), ('item', at('Number', 2), -14, 'slot 3 lights'),
        ('ok', at('server', 0), -19, 'Server lang check'), ('no', at('browser'), -13, 'Browser crossed out'), ('ok', at('row'), -19, 'RLS on check'),
        ('no', at('record'), -13, 'Denied'), ('key', at('slash'), -8, 'command appears'), ('no', at('live'), -13, 'Live app crossed out'), ('close', at('Happy'), -14, 'close')]
out = []
for name, t, gdb, why in CUES:
    y, sr = sf.read(f'assets/sfx-{name}.wav', always_2d=True); assert sr == SR
    if y.shape[1] == 1: y = np.repeat(y, 2, 1)
    a = int(t * SR); e = min(N, a + len(y)); mix[a:e] += y[:e - a] * 10 ** (gdb / 20)
    out.append(dict(sound=name, time=round(t, 3), gain_db=gdb, why=why))
json.dump(out, open('assets/sfx-cues.json', 'w'), indent=1)
sf.write('assets/mix-raw.wav', mix / max(1, np.abs(mix).max() / .98), SR, subtype='FLOAT')
print('bed gain', round(g, 1))
