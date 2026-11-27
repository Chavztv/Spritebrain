"""Three attention-first cover variations (Teng 2026-11-19: "make your own version that is best… give me some variations").
  python tools/cover_variants.py <HQ.mp4> <sec> <x0,y0,x1,y1> <out_dir>      (made for 008; words are 008's)
  B "big face"   : huge reaction face fills the top, 2-word hook, arrow to the code screen
  C "versus"     : timeline crossed out vs glowing code, Chavz between, ❌ / ✅
  D "brand pop"  : yellow/black high contrast (Chavz brand), pointing at the viewer, one giant line
Free, local. Sprite poses from character/library (no big toothy grin)."""
import os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H = 1080, 1920
SB = 'I:/SPRITEBRAIN/'
FT = SB + 'projects/chavzloop-008-kino/film/fonts/BarlowCond-XBI.ttf'
ANT = SB + 'projects/chavzloop-008-kino/film/fonts/Anton-Regular.ttf'
EMO = 'C:/Windows/Fonts/seguiemj.ttf'
CYAN, BLUE, VIOLET, PINK, GOLD, INK, RED = (64, 224, 255), (40, 110, 255), (154, 139, 242), (255, 92, 214), (255, 210, 63), (17, 17, 17), (235, 52, 52)
HQ, SEC, CROP, OUT = sys.argv[1:5]
os.makedirs(OUT, exist_ok=True)
fp = os.path.join(tempfile.gettempdir(), 'cv_frame.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', SEC, '-i', HQ, '-frames:v', '1', fp], check=True)
FRAME = Image.open(fp).convert('RGB').crop(tuple(int(v) for v in CROP.split(',')))

def glow(layer, r, k=2):
    g = layer.filter(ImageFilter.GaussianBlur(r))
    for _ in range(k - 1): g = ImageChops.add(g, g)
    return g

def navy(cx=760, cy=700):
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt((xx - cx) ** 2 + ((yy - cy) / 1.15) ** 2)
    b = np.zeros((H, W, 3), np.float32); b[:] = (5, 9, 30); b += (np.clip(1 - d / 900, 0, 1) ** 2)[..., None] * np.array([20, 90, 200], np.float32)
    return Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).convert('RGBA')

def sprite(pose, h, rim=CYAN):
    s = Image.open(SB + f'character/library/poses/{pose}.png').convert('RGBA'); s = s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
    e = Image.new('RGBA', (s.width + 40, s.height + 40), (0, 0, 0, 0)); a = Image.new('L', e.size, 0); a.paste(s.split()[3], (20, 20)); a = a.filter(ImageFilter.MaxFilter(17))
    e.paste((255, 255, 255, 255), (0, 0), a)
    r = Image.new('RGBA', e.size, (0, 0, 0, 0)); r.paste(rim + (255,), (0, 0), a.filter(ImageFilter.MaxFilter(9)))
    e.alpha_composite(s, (20, 20)); return e, r

def put_sprite(img, pose, h, x, y, rim=CYAN, crop=None):
    e, r = sprite(pose, h, rim)
    if crop:
        e, r = e.crop(crop), r.crop(crop)
        fade = Image.fromarray((np.clip((e.height - np.arange(e.height)) / 260, 0, 1)[:, None] * np.ones((1, e.width)) * 255).astype(np.uint8))
        e.putalpha(ImageChops.multiply(e.split()[3], fade)); r.putalpha(ImageChops.multiply(r.split()[3], fade))  # no hard cut line
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.alpha_composite(r, (x, y))
    img = Image.alpha_composite(img, glow(lay, 22)); img.alpha_composite(e, (x, y)); return img

def panel(img, w, h, x, y, ang, col=CYAN, src=None):
    p = (src or FRAME).resize((w, h)).convert('RGBA')
    f = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); ImageDraw.Draw(f).rounded_rectangle([4, 4, w + 36, h + 36], 24, outline=col + (255,), width=8)
    f.alpha_composite(p, (20, 20)); f = f.rotate(ang, resample=Image.BICUBIC, expand=True)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.alpha_composite(f, (x, y))
    return Image.alpha_composite(Image.alpha_composite(img, glow(lay, 26)), lay)

def text(img, s, size, x, y, fill=(255, 255, 255), stroke=BLUE, font=FT, ang=0, center=False, extrude=True):
    f = ImageFont.truetype(font, size); t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    w = d.textlength(s, font=f); x = (W - w) / 2 if center else x; sw = max(6, size // 14)
    if extrude:
        for k in range(1, 9): d.text((x + k * .6, y + k), s, font=f, fill=(8, 14, 48, 255), stroke_width=sw, stroke_fill=(8, 14, 48, 255))
    d.text((x, y), s, font=f, fill=fill + (255,), stroke_width=sw, stroke_fill=stroke + (255,))
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).text((x, y), s, font=f, fill=stroke + (255,), stroke_width=size // 8, stroke_fill=stroke + (255,))
    lay = Image.alpha_composite(glow(g, 16), t)
    if ang: lay = lay.rotate(ang, resample=Image.BICUBIC, center=(x + w / 2, y + size / 2))
    return Image.alpha_composite(img, lay), x + w

def emoji(img, ch, size, x, y): ImageDraw.Draw(img).text((x, y), ch, font=ImageFont.truetype(EMO, size), embedded_color=True); return img

def rings(img, cx, cy, cols=(CYAN, BLUE, CYAN, VIOLET)):
    fx = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fx)
    for i, c in enumerate(cols): r = 320 + i * 95; d.arc([cx - r, cy - r, cx + r, cy + r], 200, 520, fill=c + (255,), width=6 - i)
    return Image.alpha_composite(Image.alpha_composite(img, glow(fx, 10)), fx)

# ---------------- B: big face — the reaction IS the thumbnail
img = rings(navy(700, 1200), 700, 1250)
img = panel(img, 470, 440, 560, 1010, -7)
img = put_sprite(img, 'surprised', 2050, -240, -60, crop=(0, 0, 1500, 1150))          # head + hands only, huge
arr = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ad = ImageDraw.Draw(arr)              # red arrow from the face to the code
ad.line([(560, 900), (700, 1030)], fill=RED + (255,), width=26); ad.polygon([(745, 1075), (650, 1040), (705, 985)], fill=RED + (255,))
img = Image.alpha_composite(Image.alpha_composite(img, glow(arr, 8)), arr)
img, _ = text(img, 'WALANG', 150, 60, 1430, stroke=BLUE)
img, e = text(img, 'EDITING APP?!', 176, 40, 1580, stroke=PINK)
img = emoji(img, '😳', 110, min(e + 10, W - 120), 1615)
img.convert('RGB').save(os.path.join(OUT, 'B-big-face.png'))

# ---------------- C: versus — old way crossed out, new way glowing
img = navy(540, 900)
tl = Image.new('RGB', (480, 420), (28, 28, 34)); td = ImageDraw.Draw(tl)                 # a plain editing timeline (drawn, no brand)
for r, (c, xs) in enumerate([((120, 120, 140), [(20, 150), (170, 330), (350, 460)]), ((90, 150, 230), [(20, 210), (230, 460)]), ((80, 190, 120), [(20, 300), (320, 460)]), ((200, 120, 80), [(60, 260)])]):
    for a, b in xs: td.rounded_rectangle([a, 60 + r * 85, b, 120 + r * 85], 8, fill=c)
td.line([(240, 30), (240, 410)], fill=(255, 210, 63), width=4)
gtl = Image.fromarray((np.asarray(tl.convert('L'))[..., None] * np.array([1, .55, .55])).astype(np.uint8))   # dull red-grey: the old way
img = panel(img, 430, 380, 20, 230, 6, col=(150, 60, 60), src=gtl)
img = panel(img, 470, 420, 560, 200, -6)
x = Image.new('RGBA', (W, H), (0, 0, 0, 0)); xd = ImageDraw.Draw(x); xd.line([(70, 300), (460, 650)], fill=RED + (255,), width=34); xd.line([(460, 300), (70, 650)], fill=RED + (255,), width=34)
img = Image.alpha_composite(img, x)
img = emoji(img, '✅', 130, 880, 620)
img, _ = text(img, 'VS', 150, 0, 380, fill=GOLD, stroke=INK, center=True)
img = put_sprite(img, 'shrug', 900, 180, 760)
img, e1 = text(img, 'TIMELINE', 120, 0, 1500, fill=(255, 190, 190), stroke=RED, center=True)
img = emoji(img, '❌', 90, e1 + 14, 1520)
img, e2 = text(img, 'CODE LANG', 150, 0, 1640, fill=(255, 255, 255), stroke=CYAN, center=True)
img = emoji(img, '✅', 110, e2 + 14, 1665)
img.convert('RGB').save(os.path.join(OUT, 'C-versus.png'))

# ---------------- D: brand pop — yellow / black, one giant line, pointing at you
img = Image.new('RGBA', (W, H), GOLD + (255,)); d = ImageDraw.Draw(img)
for k in range(-6, 14): d.polygon([(k * 160, 0), (k * 160 + 70, 0), (k * 160 - 560, H), (k * 160 - 630, H)], fill=(245, 196, 40, 255))   # subtle stripes
img = panel(img, 470, 440, 560, 180, -6, col=INK)
img = put_sprite(img, 'arms-crossed', 1150, -40, 620, rim=INK)
blk = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(blk).polygon([(0, 1380), (W, 1300), (W, 1760), (0, 1840)], fill=INK + (255,))
img = Image.alpha_composite(img, blk)
img, _ = text(img, 'WALA AKONG', 120, 0, 1360, fill=GOLD, stroke=INK, font=ANT, center=True, extrude=False)
img, e = text(img, 'EDITING APP', 190, 50, 1500, fill=(255, 255, 255), stroke=INK, font=ANT, extrude=False)
img = emoji(img, '🤯', 120, min(e + 10, W - 130), 1545)
img.convert('RGB').save(os.path.join(OUT, 'D-brand-pop.png'))
print('B, C, D ->', OUT)

# ---------------- E / F: versus + BIG FACE (Teng 2026-11-19: "i like the c but … put the big face instead of our regular sprite";
# F = the same in D's yellow/black brand style, which he also liked)
def versus_top(img, frame_col, bad_col):
    img = panel(img, 430, 380, 20, 200, 6, col=bad_col, src=gtl)
    img = panel(img, 470, 420, 560, 170, -6, col=frame_col)
    x = Image.new('RGBA', (W, H), (0, 0, 0, 0)); xd = ImageDraw.Draw(x)
    xd.line([(70, 270), (460, 620)], fill=RED + (255,), width=34); xd.line([(460, 270), (70, 620)], fill=RED + (255,), width=34)
    img = Image.alpha_composite(img, x)
    return emoji(img, '✅', 130, 880, 590)
FACE = dict(pose='surprised', h=1700, crop=(0, 0, 1300, 960))
e_, _ = sprite(FACE['pose'], FACE['h']); fx_ = (W - min(FACE['crop'][2], e_.width)) // 2

img = versus_top(navy(540, 900), CYAN, (150, 60, 60))
img, _ = text(img, 'VS', 150, 0, 350, fill=GOLD, stroke=INK, center=True)
img = put_sprite(img, FACE['pose'], FACE['h'], fx_, 600, crop=FACE['crop'])
shade = np.zeros((H, W, 4), np.uint8); shade[..., :3] = (5, 9, 30); shade[..., 3] = (np.clip((np.arange(H) - 1330) / 200, 0, 1) * 255).astype(np.uint8)[:, None]
img = Image.alpha_composite(img, Image.fromarray(shade, 'RGBA'))  # dark floor under the chin (no haze)
img, e1 = text(img, 'TIMELINE', 120, 0, 1530, fill=(255, 190, 190), stroke=RED, center=True)
img = emoji(img, '❌', 90, e1 + 14, 1550)
img, e2 = text(img, 'CODE LANG', 150, 0, 1670, fill=(255, 255, 255), stroke=CYAN, center=True)
img = emoji(img, '✅', 110, e2 + 14, 1695)
img.convert('RGB').save(os.path.join(OUT, 'E-versus-bigface.png'))

img = Image.new('RGBA', (W, H), GOLD + (255,)); d = ImageDraw.Draw(img)
for k in range(-6, 14): d.polygon([(k * 160, 0), (k * 160 + 70, 0), (k * 160 - 560, H), (k * 160 - 630, H)], fill=(245, 196, 40, 255))
img = versus_top(img, INK, (120, 40, 40))
img, _ = text(img, 'VS', 150, 0, 350, fill=(255, 255, 255), stroke=INK, font=ANT, center=True, extrude=False)
img = put_sprite(img, FACE['pose'], FACE['h'], fx_, 600, rim=INK, crop=FACE['crop'])
blk = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(blk).polygon([(0, 1500), (W, 1440), (W, 1860), (0, 1900)], fill=INK + (255,))
img = Image.alpha_composite(img, blk)
img, e1 = text(img, 'TIMELINE', 110, 0, 1490, fill=(255, 120, 120), stroke=INK, font=ANT, center=True, extrude=False)
img = emoji(img, '❌', 80, e1 + 14, 1510)
img, e2 = text(img, 'CODE LANG', 170, 0, 1620, fill=GOLD, stroke=INK, font=ANT, center=True, extrude=False)
img = emoji(img, '✅', 110, e2 + 14, 1660)
img.convert('RGB').save(os.path.join(OUT, 'F-versus-bigface-yellow.png'))
print('E, F ->', OUT)
