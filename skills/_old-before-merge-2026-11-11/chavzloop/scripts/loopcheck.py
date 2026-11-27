"""chavzloop loop gate: the first and last frames of the finished MP4 must match.
   <lemo .venv python> loopcheck.py <film.mp4> [max_mean_diff=1.0]
Extracts frame 0 and the final frame with ffmpeg and compares them (mean absolute difference, 0-255).
Exit 0 = PASS, 1 = FAIL. Compression noise alone is ~0.2."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageChops, ImageStat
mp4 = sys.argv[1]; lim = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
d = tempfile.mkdtemp(); a, b = os.path.join(d, 'first.png'), os.path.join(d, 'last.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-vf', r'select=eq(n\,0)', '-frames:v', '1', a], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.2', '-i', mp4, '-vf', 'reverse', '-frames:v', '1', b], check=True)
m = ImageStat.Stat(ImageChops.difference(Image.open(a).convert('L'), Image.open(b).convert('L'))).mean[0]
print(f"LOOP {'PASS' if m <= lim else 'FAIL'}: first vs last frame mean difference {m:.2f} / 255 (limit {lim})")
sys.exit(0 if m <= lim else 1)
