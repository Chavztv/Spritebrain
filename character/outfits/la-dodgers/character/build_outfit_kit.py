"""CHAVZ outfit kit (Option A): the approved original head on an outfit body, so the approved Higgsfield swaps and blink fit exactly.
usage: python build_outfit_kit.py <outfit.png> <new kit folder>   (needs numpy, pillow, scipy, e.g. CHAVZ_PHASE1B/venv)
Reads only: the outfit PNG, _chavz-kit/character/chavz-fullbody-master.png and _chavz-kit-higgsfield/character/*.
Writes only inside <new kit folder>/character/. The approved kit is never touched.
- master-outfit.png: 2160x3840 cutout. Rows above y=1700 (hair, face, ears) come from the master; below that, the master's face
  down to its jawline, and the outfit everywhere else. The outfit's own redrawn head is dropped.
- base.png / blink.png: same placement as the approved kit (placement.json), so the face sits on the same pixels.
- swaps/*.png: the approved swaps with their mask clipped to the head, so they no longer paint the old jacket collar under the chin."""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

VP = Path('F:/dante/CLAUDE/herk-edit-kit/video-projects')
MASTER = VP / '_chavz-kit' / 'character' / 'chavz-fullbody-master.png'
KIT = VP / '_chavz-kit-higgsfield' / 'character'
OUTFIT, OUT = Path(sys.argv[1]), Path(sys.argv[2]) / 'character'
CUT = 1700  # above this row everything is head (clothing starts ~1820 in all outfits)
(OUT / 'swaps').mkdir(parents=True, exist_ok=True)

M = np.asarray(Image.open(MASTER).convert('RGBA')).astype(np.float32)
F = np.asarray(Image.open(OUTFIT).convert('RGBA')).astype(np.float32)
assert M.shape == F.shape, (M.shape, F.shape)
Hh, Ww = M.shape[:2]; yy = np.arange(Hh)[:, None]

# ---- master jawline: warm-skin region (blurred so stubble counts) + a smooth chin curve where the neck shows
bl = np.dstack([ndi.gaussian_filter(M[..., i], 8) for i in range(3)])
R, G, B = bl[..., 0], bl[..., 1], bl[..., 2]
skin = (R > G) & (G >= B) & (R - B > 18) & (R > 60) & (M[..., 3] > 128)
lab, _ = ndi.label(skin); face = ndi.binary_opening(ndi.binary_fill_holes(lab == lab[1450, 1080]), iterations=3)
jaw = np.array([np.flatnonzero(face[:, x]).max() if face[:, x].any() else -1 for x in range(Ww)], float)
L = ndi.gaussian_filter(M[..., :3].mean(-1), 4); gy = np.diff(L, axis=0)
cx = np.arange(880, 1221); cy = np.array([1930 + np.argmax(gy[1930:2040, x]) for x in cx])  # beard -> neck step
sx = np.r_[np.arange(640, 781), np.arange(1360, 1501)]
p = np.polyfit(np.r_[sx, cx], np.r_[jaw[sx], cy], 4)
r = np.arange(781, 1360); jaw[r] = np.minimum(np.polyval(p, r), jaw[r])
low = face & (yy <= jaw[None, :] + 1)  # whole face, so the feather only acts on the outer jaw edge (no seam at CUT)

# ---- blend weight: 1 = master. Hard above CUT, 2 px feather along the jaw.
t = ndi.gaussian_filter(low.astype(np.float32), 2); t[:CUT] = 1
outfit_at_cut = ((F[CUT - 10:CUT + 10, :, 3] > 32) & ~face[CUT - 10:CUT + 10]).sum()
print('outfit pixels at the cut row outside the face (should be 0):', int(outfit_at_cut))
pm = lambda A: np.dstack([A[..., :3] * A[..., 3:] / 255, A[..., 3:]])
C = t[..., None] * pm(M) + (1 - t[..., None]) * pm(F)
a = C[..., 3:]; rgb = np.where(a > 0, C[..., :3] * 255 / np.maximum(a, 1e-6), 0)
comp = Image.fromarray(np.dstack([rgb, a]).round().clip(0, 255).astype(np.uint8), 'RGBA')
comp.save(OUT / 'master-outfit.png')
Image.fromarray((t * 255).round().astype(np.uint8)).save(OUT / 'head-mask.png')

# ---- frame: same placement as the approved kit
pl = json.load(open(KIT / 'placement.json')); s = pl['scale']; ox, oy = pl['offset']
def place(im, bg):
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    out = Image.new(im.mode if bg is None else 'RGBA', (840, 1440), 0 if bg is None else bg)
    if bg is None: out.paste(im, (round(ox), round(oy)))
    else: out.alpha_composite(im, (round(ox), round(oy)))
    return out
base = place(comp, (255, 255, 255, 255))
base.save(OUT / 'base.png')
hf = np.asarray(place(Image.fromarray((t * 255).round().astype(np.uint8)), None)).astype(np.float32) / 255

kb = np.asarray(Image.open(KIT / 'base.png').convert('RGB')).astype(np.int16)
kk = np.asarray(Image.open(KIT / 'blink.png').convert('RGB')).astype(np.int16)
nb = np.asarray(base.convert('RGB')).astype(np.int16)
inner = ndi.binary_erosion(hf > .99, iterations=6)
print('head pixels identical to approved base.png: %.2f%%  (max diff %d)' % ((nb[inner] == kb[inner]).all(-1).mean() * 100, np.abs(nb - kb)[inner].max()))

# ---- blink: approved eyelids on the new base (only where the approved blink differs from the approved base)
eye = np.abs(kk - kb).max(-1) > 0
assert (hf[eye] > .99).all(), 'blink area leaves the head'
bk = nb.copy(); bk[eye] = kk[eye]
Image.fromarray(np.dstack([bk.astype(np.uint8), np.full((1440, 840), 255, np.uint8)]), 'RGBA').save(OUT / 'blink.png')

# ---- swaps: approved art, mask clipped to the head
win = hf[130:970]
for m in ('closed', 'small', 'open', 'wide', 'round'):
    sw = np.asarray(Image.open(KIT / f'swaps/{m}.png').convert('RGBA')).astype(np.float32)
    cut = (sw[..., 3] * (1 - win)).sum() / max(sw[..., 3].sum(), 1)
    sw[..., 3] *= win
    Image.fromarray(sw.round().astype(np.uint8), 'RGBA').save(OUT / f'swaps/{m}.png')
    print(f'swap {m:6s}: {cut * 100:.1f}% of its mask was below the jaw (removed)')
json.dump({**pl, 'master': 'character/master-outfit.png', 'outfit_source': str(OUTFIT).replace('\\', '/'),
           'head_from': str(MASTER).replace('\\', '/'), 'built_by': 'character/build_outfit_kit.py'}, open(OUT / 'placement.json', 'w'), indent=1)
shutil.copy(__file__, OUT / 'build_outfit_kit.py')
print('done ->', OUT)
