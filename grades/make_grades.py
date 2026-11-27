"""Chavz brand grades. Writes one 33-point .cube LUT per look into this folder.
Works on Rec.709 video values. Skin tones are pulled back toward the original so faces stay natural.
usage: python make_grades.py"""
from pathlib import Path
import numpy as np

N = 33
HERE = Path(__file__).parent
LUMA = np.array([.2126, .7152, .0722])


def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def curve(x, contrast, pivot=.45):
    """Filmic S-curve around a pivot; contrast 0 leaves the image alone."""
    s = pivot + (x - pivot) * (1 + contrast) - contrast * (x - pivot) ** 3 * 4
    return np.clip(s, 0, 1)


def skin_mask(rgb):
    """1 on orange-brown skin hues, 0 elsewhere. Saturated UI orange (#c4622d) is mostly excluded."""
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx, mn = rgb.max(-1), rgb.min(-1)
    sat = (mx - mn) / (mx + 1e-6)
    hue = (g - b) / (mx - mn + 1e-6)  # 0 red .. 1 yellow when red is the max
    return (r >= g) * (g >= b) * smooth(.12, .25, sat) * (1 - smooth(.55, .68, sat)) * smooth(.15, .3, hue) * (1 - smooth(.7, .9, hue)) * smooth(.15, .3, mx)


def grade(rgb, contrast, sat, shadow, high, lift, roll, skin_keep):
    y0 = (rgb * LUMA).sum(-1, keepdims=True)
    out = curve(rgb, contrast)
    y = (out * LUMA).sum(-1, keepdims=True)
    out = y + (out - y) * sat                                     # saturation
    out = out + np.array(shadow) * (1 - smooth(.0, .5, y))        # tint shadows
    out = out + np.array(high) * smooth(.5, 1, y)                 # tint highlights
    out = lift + out * (1 - lift)                                 # soft matte blacks
    out = np.where(out > .9, .9 + (out - .9) * roll, out)         # highlight roll-off
    m = skin_mask(rgb)[..., None] * skin_keep                     # protect skin
    keep = curve(rgb, contrast * .7)
    out = out * (1 - m) + keep * m
    return np.clip(out, 0, 1)


LOOKS = {
    # Warm honey highlights, cool deep shadows, gentle contrast. The recommended house look.
    'chavz-gold': dict(contrast=.14, sat=1.10, shadow=(-.018, .002, .022), high=(.016, .004, -.026), lift=.012, roll=.8, skin_keep=.7),
    # Darker coffee tones, matte blacks, calmer colour.
    'chavz-kape': dict(contrast=.2, sat=.94, shadow=(.012, -.002, -.014), high=(.002, -.012, -.05), lift=.03, roll=.62, skin_keep=.6),
    # Punchy teal and orange for a modern tech feel.
    'chavz-signal': dict(contrast=.24, sat=1.2, shadow=(-.04, .008, .05), high=(.024, .002, -.03), lift=.0, roll=.85, skin_keep=.75),
}

g = np.linspace(0, 1, N)
b, gr, r = np.meshgrid(g, g, g, indexing='ij')  # .cube order: red changes fastest
grid = np.stack([r, gr, b], -1).reshape(-1, 3)
for name, p in LOOKS.items():
    out = grade(grid, **p)
    lines = [f'TITLE "{name}"', f'LUT_3D_SIZE {N}', 'DOMAIN_MIN 0.0 0.0 0.0', 'DOMAIN_MAX 1.0 1.0 1.0']
    lines += [f'{a:.6f} {c:.6f} {d:.6f}' for a, c, d in out]
    (HERE / f'{name}.cube').write_text('\n'.join(lines) + '\n')
    print(name, 'written')
