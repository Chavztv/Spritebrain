"""Shorten long pauses only, between phrases, so the voice fits the 30-second limit. Writes source/voice-tight.wav and analysis/voice-cuts.json."""
import json, re, subprocess
import numpy as np
SR, KEEP, FADE = 48000, .22, int(.008 * 48000)
src = 'source/voice.mp3'
log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', src, '-af', 'silencedetect=noise=-35dB:d=0.28', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = [float(v) for v in re.findall(r'silence_start: ([\d.]+)', log)]; en = [float(v) for v in re.findall(r'silence_end: ([\d.]+)', log)]
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
cuts = [(a + KEEP / 2, b - KEEP / 2) for a, b in zip(st, en) if b - a > KEEP + .02 and b < len(x) / SR - .05]
parts, pos = [], 0
for a, b in cuts:
    parts.append(x[pos:int(a * SR)]); pos = int(b * SR)
parts.append(x[pos:])
out = parts[0]
ramp = np.linspace(0, 1, FADE, dtype=np.float32)
for p in parts[1:]:
    out = np.concatenate([out[:-FADE], out[-FADE:] * ramp[::-1] + p[:FADE] * ramp, p[FADE:]])
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le', 'source/voice-tight.wav'], stdin=subprocess.PIPE)
p.stdin.write(out.tobytes()); p.stdin.close(); p.wait()
json.dump({'cuts': cuts, 'reason': 'Pauses shortened to 0.22 s to stay under 30 seconds; no words removed.'}, open('analysis/voice-cuts.json', 'w'), indent=1)
print('cuts', len(cuts), 'from', round(len(x) / SR, 2), 'to', round(len(out) / SR, 2))
