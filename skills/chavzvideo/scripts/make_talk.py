"""Full-length talking clip: voice -> mouth swaps + eyelid blink, 840x1440 on white (the edit multiplies it).
usage: python make_talk.py <voice> <seconds> <out.mp4> --words <voice.whisper.json> [--kit <kit folder>]
With --words the mouth follows the spoken words (use this). Without it, shapes are guessed from loudness only.
Viseme rules adapted from talking-explainer (MIT, see LICENSE-talking-explainer.txt in the kit)."""
import argparse, subprocess
from collections import Counter
from pathlib import Path
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('voice'); ap.add_argument('seconds', type=float); ap.add_argument('out')
ap.add_argument('--words'); ap.add_argument('--kit', default='F:/dante/CLAUDE/herk-edit-kit/video-projects/_chavz-kit')
a = ap.parse_args()
AUD, D, OUT, FPS, C = a.voice, a.seconds, a.out, 30, Path(a.kit) / 'character'
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', AUD, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32)
mrate, lead = 15, 0.03
mh = 16000 // mrate; mn = len(x) // mh
win = np.hanning(1024).astype(np.float32); fr = np.fft.rfftfreq(1024, 1 / 16000)
rms, cen, hf = np.zeros(mn), np.zeros(mn), np.zeros(mn)
for i in range(mn):
    c = i * mh + mh // 2
    seg = x[max(0, c - 512):c + 512]
    seg = np.pad(seg, (0, 1024 - len(seg))) if len(seg) < 1024 else seg
    sp = np.abs(np.fft.rfft(seg * win)) ** 2; tot = sp.sum() + 1e-12
    rms[i] = np.sqrt((x[i * mh:(i + 1) * mh] ** 2).mean()); cen[i] = (sp * fr).sum() / tot; hf[i] = sp[fr > 3500].sum() / tot
lv = np.clip(rms / (np.percentile(rms, 95) + 1e-9), 0, 1); voiced = lv > 0.1
c30, c70, h80 = np.percentile(cen[voiced], 30), np.percentile(cen[voiced], 70), np.percentile(hf[voiced], 80)
vis = []
for i in range(mn):
    if not voiced[i]:
        j = i
        while j < mn and not voiced[j]: j += 1
        k = i
        while k > 0 and not voiced[k - 1]: k -= 1
        vis.append('rest' if j - k >= 4 else 'closed')
    elif hf[i] > h80 and lv[i] < .55: vis.append('fv')
    elif lv[i] < .3: vis.append('small')
    elif cen[i] < c30: vis.append('round')
    elif cen[i] > c70: vis.append('wide')
    else: vis.append('open')
for i in range(1, mn - 1):
    if vis[i - 1] == vis[i + 1] != vis[i] and vis[i] != 'closed': vis[i] = vis[i - 1]
vis = ['small' if v == 'fv' else v for v in vis]  # the fv image read as lip biting (user note), and its detector fires on s sounds
wv = None
if a.words:
    import sys; sys.path.insert(0, str(Path(__file__).parent))
    from word_visemes import frames
    h30 = 16000 // FPS; n30 = len(x) // h30; e30 = np.sqrt((x[:n30 * h30].reshape(n30, h30) ** 2).mean(1)); l30 = np.clip(e30 / (np.percentile(e30, 95) + 1e-9), 0, 1)
    wv = frames(a.words, int(round(D * FPS)), FPS, lambda f: float(l30[f]) if f < n30 else 0.0)  # per-frame level, so pauses shut on time
    print('word mouth frames', Counter(wv))
    import json; json.dump(wv, open(Path(OUT).with_suffix('.mouth.json'), 'w'))
print('frames', mn, Counter(vis))
if not wv:
    import json; json.dump([vis[min(mn - 1, int((f / FPS + lead) * mrate))] for f in range(int(round(D * FPS)))], open(Path(OUT).with_suffix('.mouth.json'), 'w'))

base = Image.open(C / 'base.png').convert('RGBA')
blink = Image.open(C / 'blink.png').convert('RGBA')
sw = {m: Image.open(C / f'swaps/{m}.png').convert('RGBA') for m in ('closed', 'small', 'open', 'wide', 'round')}
W, H = base.size
times = [2.2, 6.6, 9.1, 13.9, 18.1, 22.1]
while times[-1] < D: times.append(times[-1] + (4.4, 2.5, 4.8, 4.2, 4.0)[len(times) % 5])
blinks = [int(t * FPS) for t in times]; BW = {0: .5, 1: 1, 2: 1, 3: .5}
cache = {}
def fig(m, b):
    if (m, b) not in cache:
        im = (blink if b else base).copy()
        if m != 'rest': im.alpha_composite(sw[m], (0, 130))
        cache[(m, b)] = im.convert('RGB')
    return cache[(m, b)]
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
    '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', '-g', '30', OUT], stdin=subprocess.PIPE)
for f in range(int(round(D * FPS))):
    t = f / FPS
    i = min(mn - 1, int((t + lead) * mrate))
    m = wv[f] if wv else (vis[i] if t < len(x) / 16000 else 'rest')
    bw = next((BW[f - s] for s in blinks if f - s in BW), 0)
    im = Image.blend(fig(m, False), fig(m, True), bw) if bw else fig(m, False)
    dy = int(round(-5 * lv[min(mn - 1, int(t * mrate))]))
    layer = Image.new('RGB', (W, H), (255, 255, 255)); layer.paste(im, (0, dy))
    p.stdin.write(layer.tobytes())
p.stdin.close(); p.wait()
