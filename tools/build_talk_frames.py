"""Library → film-ready Chavz frames (free, local).
talk/<mouth>_open.png and talk/<mouth>_blink.png: mouth-rest is the ONE fixed base; each mouth (and the blink eyes)
is aligned to it (best shift within ±16 px) and only that area is pasted in with a soft oval mask, so the body never
shimmers between mouths. poses/<name>.png: the 22 library poses at the same scale. One scale for everything:
a standing Chavz is STAND px tall. Writes frames.json (sizes) for the film.
    python tools/build_talk_frames.py <library dir> <out dir>
"""
import sys, os, json
import numpy as np
from PIL import Image, ImageFilter

LIB, OUT = sys.argv[1], sys.argv[2]
STAND = 1000
MOUTHS = ['rest', 'mbp', 'small', 'ee', 'ah', 'oh', 'oo', 'fv', 'l'] + (['mid'] if os.path.exists(os.path.join(LIB, 'faces', 'mouth-mid.png')) else [])
MOUTH_C, MOUTH_R = (552, 1000), (215, 160)        # oval around mouth + jaw, base-image px
EYES_C, EYES_R = (545, 645), (245, 80)

def load(n): return Image.open(os.path.join(LIB, 'faces', n + '.png')).convert('RGBA')
base = load('mouth-rest'); W, H = base.size
g = lambda im: np.asarray(im.convert('L').resize((W // 4, H // 4)), float)

def align(im, c, r):
    """shift im (±16 px) so the area around oval c/r best matches the base; returns the shifted image"""
    x0, y0, x1, y1 = (c[0] - r[0] * 1.6) // 4, (c[1] - r[1] * 1.8) // 4, (c[0] + r[0] * 1.6) // 4, (c[1] + r[1] * 1.8) // 4
    A, B = g(base)[int(y0):int(y1), int(x0):int(x1)], g(im)
    best = (1e18, 0, 0)
    for dy in range(-4, 5):
        for dx in range(-4, 5):
            e = ((B[int(y0) + dy:int(y1) + dy, int(x0) + dx:int(x1) + dx] - A) ** 2).mean()
            if e < best[0]: best = (e, dx, dy)
    _, dx, dy = best
    return im.transform(im.size, Image.AFFINE, (1, 0, dx * 4, 0, 1, dy * 4), resample=Image.BICUBIC)

def oval(c, r, feather):
    m = Image.new('L', (W, H), 0); from PIL import ImageDraw
    ImageDraw.Draw(m).ellipse((c[0] - r[0], c[1] - r[1], c[0] + r[0], c[1] + r[1]), fill=255)
    return m.filter(ImageFilter.GaussianBlur(feather))

def paste(dst, src, mask):
    """paste src through mask, but only where dst itself is opaque (a source with a white background never leaks outside the face)"""
    from PIL import ImageChops
    m = ImageChops.multiply(mask, dst.getchannel('A'))
    out = dst.copy(); out.paste(src.convert('RGB'), (0, 0), m); return out

mouth_mask, eyes_mask = oval(MOUTH_C, MOUTH_R, 28), oval(EYES_C, EYES_R, 18)
blink = align(load('eyes-blink'), EYES_C, EYES_R)
bb = base.getbbox(); k = STAND / (bb[3] - bb[1])
os.makedirs(os.path.join(OUT, 'talk'), exist_ok=True); os.makedirs(os.path.join(OUT, 'poses'), exist_ok=True)
meta = {'stand': STAND, 'talk': {}, 'poses': {}}
for m in MOUTHS:
    f = base if m == 'rest' else paste(base, align(load('mouth-' + m), MOUTH_C, MOUTH_R), mouth_mask)
    for eyes, im in (('open', f), ('blink', paste(f, blink, eyes_mask))):
        im = im.crop(bb); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        im.save(os.path.join(OUT, 'talk', f'{m}_{eyes}.png'))
meta['talk'] = {'w': im.width, 'h': im.height,
                'head': {'x': (MOUTH_C[0] - bb[0]) * k, 'y': 0, 'chin': (MOUTH_C[1] + MOUTH_R[1] + 40 - bb[1]) * k}}
# poses: the raw generations share one pixel scale; a standing pose (heart) defines it
P = os.path.join(LIB, 'poses'); ref_h = Image.open(os.path.join(P, 'heart.png')).height
for f in sorted(os.listdir(P)):
    im = Image.open(os.path.join(P, f)).convert('RGBA'); s = STAND / ref_h
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); im.save(os.path.join(OUT, 'poses', f))
    meta['poses'][f[:-4]] = {'w': im.width, 'h': im.height}
json.dump(meta, open(os.path.join(OUT, 'frames.json'), 'w'), indent=1)
print('talk', meta['talk']['w'], 'x', meta['talk']['h'], '| poses', len(meta['poses']))
