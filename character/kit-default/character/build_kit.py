"""Higgsfield kit: build swaps/<shape>.png and blink.png from the Magnific edits of source/head-ref.png.
usage: python build_kit.py   (needs numpy, pillow, scipy)
Same contract as the old kit, so make_talk.py works unchanged with --kit _chavz-kit-higgsfield:
base.png 840x1440; swaps are 840x840 pasted at (0, 130); blink.png is a full 840x1440 frame.
One shared mouth mask (the union of where every mouth edit changed), so the patch edge never moves between shapes.
Each edit is skin-matched to the base around the mouth, so there is no tone step at the mask edge."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

C = Path(__file__).resolve().parent; Y0 = 130; N = 840
MOUTHS = ('closed', 'small', 'open', 'wide', 'round')
base_full = Image.open(C / 'base.png').convert('RGB')
R = np.asarray(base_full).astype(np.float32)[Y0:Y0 + N]
def load(name): return np.asarray(Image.open(C / f'source/{name}.png').convert('RGB').resize((N, N), Image.LANCZOS)).astype(np.float32)
def blur(a, s): return np.dstack([ndi.gaussian_filter(a[..., c], s) for c in range(3)])
def change(E): return ndi.gaussian_filter(np.abs(E - R).max(-1), 2) > 28
yy, xx = np.mgrid[:N, :N]
skin = (R[..., 0] > R[..., 1]) & (R[..., 1] > R[..., 2]) & (R[..., 0] - R[..., 2] > 35)
bgw = R.min(-1) > 232  # white background around the head

def match(E, keep):
    """Scale E's colour to the base, measured on skin outside the changed area (as the old build_swaps did)."""
    w = (skin & ~keep).astype(np.float32)[..., None]
    ratio = np.clip((blur(R * w, 40) + 1e-3) / (blur(E * w, 40) + 1e-3), .85, 1.18)
    ratio = np.where(blur(w.repeat(3, -1), 40) > .02, ratio, 1)
    return (E * ratio).clip(0, 255)

# ---- mouth: one shared mask from the union of mouth changes inside the lower-face zone
E = {m: load(f'mouth-{m}') for m in MOUTHS}
zone = ((xx - 383) / 190) ** 2 + ((yy - 540) / 140) ** 2 < 1   # lips to chin, cheek to cheek
union = np.zeros((N, N), bool)
for m in MOUTHS: union |= change(E[m]) & zone
union = ndi.binary_closing(union, iterations=6)
lab, n = ndi.label(union); sizes = ndi.sum(union, lab, range(1, n + 1))
union = np.isin(lab, 1 + np.flatnonzero(sizes >= 0.05 * sizes.max()))  # drop stubble specks
core = ndi.binary_fill_holes(ndi.binary_dilation(union, iterations=10))
mask = ndi.gaussian_filter(core.astype(np.float32), 9) * zone.astype(np.float32)
mask = ndi.gaussian_filter(mask, 3)
ys, xs = np.where(mask > .5)
print('mouth mask bbox (840 window):', xs.min(), ys.min(), xs.max(), ys.max(), 'area%', round((mask > .5).mean() * 100, 2))
for m in MOUTHS:
    o = match(E[m], ndi.binary_dilation(change(E[m]), iterations=12))
    a = mask * (1 - ndi.gaussian_filter(bgw.astype(np.float32), 2))
    Image.fromarray(np.dstack([o, a * 255]).round().astype(np.uint8), 'RGBA').save(C / f'swaps/{m}.png')
    ring = (mask > .05) & (mask < .5) & skin
    print(f'{m:6s} edge tone error (RGB, should be ~0):', np.round((o - R)[ring].mean(0), 1))

# ---- blink: eyelids only, glasses frame kept from the base
Bk = load('eyes-closed')
eyes = np.zeros((N, N), bool)
for cx in (263, 498):   # lens interiors in the 840 window (measured on head-ref), inside the rim
    eyes |= ((xx - cx) / 74) ** 2 + ((yy - 337) / 55) ** 2 < 1
ch = change(Bk) & eyes
frame = ndi.binary_dilation(R.max(-1) < 70, iterations=2) & ~ndi.binary_erosion(eyes, iterations=12)  # glasses rim: keep the base
emask = ndi.gaussian_filter(eyes.astype(np.float32), 3) * eyes
emask = emask * (1 - ndi.gaussian_filter(frame.astype(np.float32), 1))
ob = match(Bk, ndi.binary_dilation(ch, iterations=8))
full = np.asarray(base_full).astype(np.float32).copy()
win = full[Y0:Y0 + N]
full[Y0:Y0 + N] = win * (1 - emask[..., None]) + ob * emask[..., None]
Image.fromarray(np.dstack([full.round().astype(np.uint8), np.full(full.shape[:2], 255, np.uint8)]), 'RGBA').save(C / 'blink.png')
ys, xs = np.where(emask > .5)
print('blink mask bbox (840 window):', xs.min(), ys.min(), xs.max(), ys.max())
# base.png as RGBA, opaque, like the old kit
Image.fromarray(np.dstack([np.asarray(base_full), np.full((1440, 840), 255, np.uint8)]), 'RGBA').save(C / 'base.png')
print('done')
