"""Cut a character out of a plain white studio background (free, local).
Flood-fills the near-white background from the image border, so white parts INSIDE the character
(t-shirt, sneakers) stay — they are walled in by darker outlines. Soft 2 px edge, trimmed, transparent PNG.
    python tools/cutout_white.py <in.png> <out.png> [--thr 238]
shortcut: a white area touching the image border or leaking through a gap in the outline is lost; check the result on a dark background.
"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

def cutout(src, dst, thr=238, crop=True):
    im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(np.int16)
    white = (a.min(axis=2) >= thr) & ((a.max(axis=2) - a.min(axis=2)) <= 14)   # near-white and grey-free
    lab, _ = ndimage.label(white)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    # shortcut: soft floor shadows stay (a grey rule also ate sneaker and shirt shading); use a real matting model for those
    bg = ndimage.binary_opening(bg, iterations=1)
    fg = ndimage.binary_erosion(~bg, iterations=1)          # one pixel in: drops the white fringe in the hair
    alpha = Image.fromarray((fg * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))
    out = im.convert('RGBA'); out.putalpha(alpha)
    if crop: out = out.crop(out.getbbox())   # --nocrop keeps the canvas, so face states stay aligned with each other
    out.save(dst)
    return out.size

if __name__ == '__main__':
    args = sys.argv[1:]; thr = 238
    if '--thr' in args: i = args.index('--thr'); thr = int(args[i + 1]); del args[i:i + 2]
    crop = '--nocrop' not in args; args = [x for x in args if x != '--nocrop']
    print(cutout(args[0], args[1], thr, crop))
