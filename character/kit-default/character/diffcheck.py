"""Check a Magnific edit against head-ref: size, alignment shift and where pixels changed."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
R = np.asarray(Image.open('source/head-ref.png').convert('RGB')).astype(np.float32)
for p in sys.argv[1:]:
    im = Image.open(p).convert('RGB'); sz = im.size
    E = np.asarray(im.resize((2048, 2048), Image.LANCZOS)).astype(np.float32)
    # best integer shift of grey images in a +-12px window, on the upper face (eyes, glasses)
    g = lambda a: a.mean(-1)[500:1000, 300:1700]
    best = min(((np.abs(np.roll(np.roll(E.mean(-1), dy, 0), dx, 1)[500:1000, 300:1700] - g(R)).mean(), dy, dx) for dy in range(-12, 13, 2) for dx in range(-12, 13, 2)))
    d = ndi.gaussian_filter(np.abs(E - R).max(-1), 3) > 30
    ys, xs = np.where(d)
    print(p, sz, 'shift dy,dx', best[1:], 'err', round(best[0], 2), 'changed%', round(d.mean() * 100, 2), 'bbox', (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) else None)
