"""Pose kit: a new body pose of the approved Chavz sprite, with the APPROVED head pasted back so the
approved Higgsfield mouth swaps and blink fit on the same pixels. (Real sprite art — nothing is pixelated.)

usage: <python with numpy, pillow, scipy> build_pose_kit.py <pose.png> <out kit folder> [--keep-lower-face]
  --keep-lower-face : keep the pose's own mouth/chin (for "shh", where the finger covers the lips); only hair,
                      eyes and glasses come from the approved head there, and that pose is not lip-synced.
Writes <out>/character/{base.png, blink.png, swaps/*.png, placement.json, master-pose.png, align.json}.
Never touches the approved kits."""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

VP = Path('F:/dante/CLAUDE/herk-edit-kit/video-projects')
MASTER = VP / '_chavz-kit' / 'character' / 'chavz-fullbody-master.png'
KIT = VP / '_chavz-kit-higgsfield' / 'character'
SWAPS = VP / '_chavz-kit-higgsfield-ny-knicks' / 'character' / 'swaps'   # same approved swaps, mask clipped to the head
POSE, OUT = Path(sys.argv[1]), Path(sys.argv[2]) / 'character'
KEEP_LOWER = '--keep-lower-face' in sys.argv
(OUT / 'swaps').mkdir(parents=True, exist_ok=True)

M = Image.open(MASTER).convert('RGBA'); Wm, Hm = M.size
Ma = np.asarray(M).astype(np.float32)
Mrgb = Ma[..., :3] * (Ma[..., 3:4] / 255) + 255 * (1 - Ma[..., 3:4] / 255)     # master on white
P0 = Image.open(POSE).convert('RGB')

# ---- head mask of the master: everything opaque above the neck line (hair, face, ears, glasses)
alpha = Ma[..., 3] > 40
NECK = 1720
head = alpha.copy(); head[NECK:] = False
lab, n = ndi.label(head); sizes = ndi.sum(head, lab, range(1, n + 1)); head = lab == (1 + int(np.argmax(sizes)))
head = ndi.binary_fill_holes(head)
ys, xs = np.where(head); hx0, hx1, hy0, hy1 = xs.min(), xs.max(), ys.min(), ys.max()

# ---- align the pose to the master on the face (eyes/glasses/nose rows), coarse-to-fine search over scale + shift
def gray(a): return a[..., :3].mean(-1) if a.ndim == 3 else a
mg = gray(Mrgb)
face_rows = slice(int(hy0 + (hy1 - hy0) * .35), int(hy0 + (hy1 - hy0) * .72))   # brows → nose, never the hands
face_cols = slice(int(hx0 + (hx1 - hx0) * .12), int(hx1 - (hx1 - hx0) * .12))
tmpl = mg[face_rows, face_cols]
def score(s, dx, dy, d=4):
    W, H = round(P0.width * s), round(P0.height * s)
    pr = np.asarray(P0.resize((W // d, H // d), Image.BILINEAR)).astype(np.float32).mean(-1)
    can = np.full((Hm // d, Wm // d), 255, np.float32)
    ox, oy = round(dx / d), round(dy / d)
    y0, x0 = max(0, oy), max(0, ox); y1, x1 = min(can.shape[0], oy + pr.shape[0]), min(can.shape[1], ox + pr.shape[1])
    can[y0:y1, x0:x1] = pr[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
    t = tmpl[::d, ::d]; c = can[face_rows.start // d: face_rows.start // d + t.shape[0], face_cols.start // d: face_cols.start // d + t.shape[1]]
    return float(np.mean(np.abs(c - t)))
# initial guess: same canvas height ratio, centred
s0 = Hm / P0.height; best = (score(s0, (Wm - P0.width * s0) / 2, 0), s0, (Wm - P0.width * s0) / 2, 0.0)
for step_s, step_xy, d in [(.02, 48, 8), (.006, 12, 4), (.002, 3, 2), (.0007, 1, 1)]:
    _, s, dx, dy = best
    for ds in (-2, -1, 0, 1, 2):
        for ex in (-2, -1, 0, 1, 2):
            for ey in (-2, -1, 0, 1, 2):
                c = (score(s + ds * step_s, dx + ex * step_xy, dy + ey * step_xy, d), s + ds * step_s, dx + ex * step_xy, dy + ey * step_xy)
                if c[0] < best[0]: best = c
err, s, dx, dy = best
print(f'aligned: scale {s:.4f}, shift ({dx:.1f}, {dy:.1f}), face error {err:.2f}/255')

# ---- pose on the master canvas (white background)
Ps = P0.resize((round(P0.width * s), round(P0.height * s)), Image.LANCZOS)
can = Image.new('RGB', (Wm, Hm), (255, 255, 255)); can.paste(Ps, (round(dx), round(dy)))
pose = np.asarray(can).astype(np.float32)

# ---- paste the approved head (feathered); for "shh" keep the pose's mouth, chin and the finger
w = head.astype(np.float32)
if KEEP_LOWER:
    w[int(hy0 + (hy1 - hy0) * .70):] = 0                      # below the nose: the pose's own lower face + finger
else:
    # keep the pose's hands where they overlap the head silhouette (e.g. a raised arm crossing the ear line)
    hand = (np.abs(pose - Mrgb).mean(-1) > 60) & ~ndi.binary_erosion(head, iterations=60)
    w[hand] = 0
w = ndi.gaussian_filter(w, 3)
outp = Mrgb * w[..., None] + pose * (1 - w[..., None])
outp[outp.mean(-1) > 246] = 255                                  # pure white, so it multiplies cleanly onto the UI
master_pose = Image.fromarray(np.clip(outp, 0, 255).astype(np.uint8))
master_pose.save(OUT / 'master-pose.png')

# ---- base / blink in the approved kit's frame (placement.json); swaps copied (same head, same pixels)
pl = json.load(open(KIT / 'placement.json')); S, (ox, oy) = pl['scale'], pl['offset']; FW, FH = pl['frame']
big = master_pose.resize((round(Wm * S), round(Hm * S)), Image.LANCZOS)
base = Image.new('RGB', (FW, FH), (255, 255, 255)); base.paste(big, (round(ox), round(oy)))
base.save(OUT / 'base.png')
# blink: the approved blink's eyelids (where it differs from the approved base), laid on this pose's base
kb, kbl = np.asarray(Image.open(KIT / 'base.png').convert('RGB')).astype(np.float32), np.asarray(Image.open(KIT / 'blink.png').convert('RGB')).astype(np.float32)
lid = ndi.gaussian_filter((np.abs(kbl - kb).mean(-1) > 6).astype(np.float32), 1.2)
b = np.asarray(base).astype(np.float32); bl = kbl * lid[..., None] + b * (1 - lid[..., None])
Image.fromarray(np.clip(bl, 0, 255).astype(np.uint8)).save(OUT / 'blink.png')
for f in SWAPS.glob('*.png'): shutil.copy(f, OUT / 'swaps' / f.name)
json.dump({**pl, 'pose_source': str(POSE), 'lipsync': not KEEP_LOWER}, open(OUT / 'placement.json', 'w'), indent=1)
json.dump({'scale': s, 'dx': dx, 'dy': dy, 'face_error': err}, open(OUT / 'align.json', 'w'), indent=1)
print('kit written to', OUT.parent)
