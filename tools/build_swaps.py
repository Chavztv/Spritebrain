"""Rebuild the kit's lower-face swaps after replacing a mouth image in character/source/.
usage: python build_swaps.py [--kit <kit folder>]. Each edit of head-ref.png is matched to the base skin, then cut with one soft mask."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ap = argparse.ArgumentParser(); ap.add_argument('--kit', default='F:/dante/CLAUDE/herk-edit-kit/video-projects/_chavz-kit')
C = Path(ap.parse_args().kit) / 'character'; Y0 = 130
base = np.asarray(Image.open(C / 'base.png').convert('RGB')).astype(np.float32)
R = base[Y0:Y0 + 840]
yy, xx = np.mgrid[:840, :840]
mask = ndi.gaussian_filter((((xx - 378) / 255) ** 2 + ((yy - 585) / 150) ** 2 < 1).astype(np.float32), 22)
def blur(a, s): return np.dstack([ndi.gaussian_filter(a[..., c], s) for c in range(3)])
for m in ('closed', 'small', 'open', 'wide', 'round'):
    E = np.asarray(Image.open(C / f'source/mouth-{m}.png').convert('RGB').resize((840, 840), Image.LANCZOS)).astype(np.float32)
    d = ndi.gaussian_filter(np.abs(E - R).max(-1), 3)
    skin = (R[..., 0] > R[..., 1]) & (R[..., 1] > R[..., 2]) & (R[..., 0] - R[..., 2] > 35)
    w = (skin & ~ndi.binary_dilation(d > 35, iterations=14)).astype(np.float32)[..., None]
    ratio = np.clip((blur(R * w, 45) + 1e-3) / (blur(E * w, 45) + 1e-3), .85, 1.18)
    ratio = np.where(blur(w.repeat(3, -1), 45) > .02, ratio, 1)
    o = (E * ratio).clip(0, 255)
    bg = ndi.gaussian_filter(((R.min(-1) > 232) & (E.min(-1) > 215) & (yy < 720)).astype(np.float32), 2)  # keep the base background
    Image.fromarray(np.dstack([o, mask * (1 - bg) * 255]).round().astype(np.uint8), 'RGBA').save(C / f'swaps/{m}.png')
    print(m, 'skin error after match', np.round((o - R)[420:520, 190:280].mean((0, 1)), 1))
