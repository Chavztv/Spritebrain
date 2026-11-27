"""Reel cover in Teng's old-page thumbnail style (social/old-page-thumbnails/), approved on 008 (2026-11-19):
shocked real-sprite Chavz on the left, a glowing hologram "transformation" on the right (a real frame of the video),
neon blue rings, big white italic hook with a coloured glow + emoji. 1080x1920.
  python tools/make_cover_oldstyle.py <HQ.mp4> <seconds> <x0,y0,x1,y1 crop of the frame> "<LINE 1>" "<LINE 2?!>" "<LINE 3>" <out.png>
      [pose=surprised] [text=bottom|top] [glow=pink|cyan|violet] [art=<AI image for the right side>]
Vary pose / text / glow per video like the old page did (Teng 2026-11-19): reaction poses from character/library/poses
that fit: surprised, thinking (hand on chin), heart (hand on chest), present-right (shows the screen), arms-crossed,
point-up, laptop. Never the same pose two videos in a row."""
import subprocess, sys, tempfile, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H = 1080, 1920
SB = 'I:/SPRITEBRAIN/'
CYAN, BLUE, VIOLET, PINK = (64, 224, 255), (40, 110, 255), (154, 139, 242), (255, 92, 214)
FT = SB + 'projects/chavzloop-008-kino/film/fonts/BarlowCond-XBI.ttf'
HQ, SEC, CROP, L1, L2, L3, OUT = sys.argv[1:8]
OPT = dict(a.split('=', 1) for a in sys.argv[8:])
POSE, TEXT, GLOW, ART = OPT.get('pose', 'surprised'), OPT.get('text', 'bottom'), OPT.get('glow', 'pink'), OPT.get('art')
assert TEXT in ('bottom', 'top'), TEXT
AY, TY = (330, -1000) if TEXT == 'top' else (0, 0)  # top text pushes the art down
FRAME = os.path.join(tempfile.gettempdir(), 'cover_frame.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', SEC, '-i', HQ, '-frames:v', '1', FRAME], check=True)
EMO = 'C:/Windows/Fonts/seguiemj.ttf'

def glow(layer, r, k=1):
    g = layer.filter(ImageFilter.GaussianBlur(r))
    for _ in range(k - 1): g = ImageChops.add(g, g)
    return g

# ---- background: deep navy, radial cyan bloom behind the hologram, rings, streaks, particles
yy, xx = np.mgrid[0:H, 0:W]
d = np.sqrt(((xx - 760) / 1.0) ** 2 + ((yy - 700 - AY) / 1.15) ** 2)
base = np.zeros((H, W, 3), np.float32)
base[:] = (5, 9, 30)
bloom = np.clip(1 - d / 900, 0, 1) ** 2
base += bloom[..., None] * np.array([20, 90, 200], np.float32)
img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')

fx = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(fx)
for r, c, w in [(300, CYAN, 6), (380, BLUE, 4), (470, CYAN, 3), (560, VIOLET, 3), (660, BLUE, 2)]:
    d2.arc([760 - r, 700 + AY - r, 760 + r, 700 + AY + r], 200, 520, fill=c + (255,), width=w)
rng = np.random.default_rng(8)
for _ in range(260):
    x, y, s = rng.integers(0, W), rng.integers(0, 1500), rng.integers(1, 4)
    d2.ellipse([x, y, x + s, y + s], fill=(150, 230, 255, int(rng.integers(90, 230))))
for x0 in (600, 980):  # vertical light streaks
    d2.line([(x0, 0), (x0 - 120, 1500)], fill=CYAN + (180,), width=3)
img = Image.alpha_composite(img, glow(fx, 10, 2)); img = Image.alpha_composite(img, fx)

# ---- right: the "transformation" = 008's real code frame in a tilted hologram panel
fr = Image.open(FRAME).convert('RGB').crop(tuple(int(v) for v in CROP.split(',')))
pw, ph = 540, 506
panel = fr.resize((pw, ph)).convert('RGBA')
tint = Image.new('RGBA', panel.size, (40, 160, 255, 50)); panel = Image.alpha_composite(panel, tint)
frame = Image.new('RGBA', (pw + 40, ph + 40), (0, 0, 0, 0)); fd = ImageDraw.Draw(frame)
fd.rounded_rectangle([4, 4, pw + 36, ph + 36], 26, outline=CYAN + (255,), width=8)
frame.alpha_composite(panel, (20, 20))
frame = frame.rotate(-6, resample=Image.BICUBIC, expand=True)
px, py = 470, 300 + AY
if ART:  # an AI "transformation" image fills the right side (old-page look), fading into the background on its left
    art = Image.open(ART).convert('RGBA'); ah = 1300; art = art.resize((int(art.width * ah / art.height), ah), Image.LANCZOS)
    m = np.ones((ah, art.width), np.float32)
    m *= np.clip(np.arange(art.width) / 260, 0, 1)[None, :]                              # left fade
    m *= np.clip((ah - np.arange(ah)) / 220, 0, 1)[:, None]                               # bottom fade into the text area
    m *= np.clip(np.arange(ah) / 160, 0, 1)[:, None]                                      # top fade (no hard edge)
    art.putalpha(Image.fromarray((m * 255).astype(np.uint8)))
    img.alpha_composite(art, (W - art.width + 40, 60 + AY))
else:
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gl.alpha_composite(frame, (px, py))
    img = Image.alpha_composite(img, glow(gl, 28, 2)); img = Image.alpha_composite(img, gl)

# ---- left: shocked Chavz (real sprite, library pose "surprised"), white sticker edge, rim light
spr = Image.open(SB + f'character/library/poses/{POSE}.png').convert('RGBA')
sh = 1180; spr = spr.resize((int(spr.width * sh / spr.height), sh), Image.LANCZOS)
a = spr.split()[3]
edge = Image.new('RGBA', (spr.width + 40, spr.height + 40), (0, 0, 0, 0))
ea = Image.new('L', edge.size, 0); ea.paste(a, (20, 20)); ea = ea.filter(ImageFilter.MaxFilter(17))
edge.paste((255, 255, 255, 255), (0, 0), ea)
rim = Image.new('RGBA', edge.size, (0, 0, 0, 0)); rim.paste(CYAN + (255,), (0, 0), ea.filter(ImageFilter.MaxFilter(9)))
sx, sy = -40 - max(0, spr.width - 560) // 2, 330 + AY  # wide poses (arms out) reach toward the panel
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.alpha_composite(rim, (sx, sy))
img = Image.alpha_composite(img, glow(lay, 22, 2))
img.alpha_composite(edge, (sx, sy)); img.alpha_composite(spr, (sx + 20, sy + 20))

# ---- text: the old style's heavy white italic hook with a coloured edge + glow, emoji
def hook(text, size, y, fill=(255, 255, 255), stroke=VIOLET, x=None):
    f = ImageFont.truetype(FT, size)
    t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
    w = td.textlength(text, font=f); x = (W - w) / 2 if x is None else x
    sw = max(6, size // 14)
    for k in range(1, 9):  # 3D extrusion, down-right, like the old "THIS?!"
        td.text((x + k * .6, y + k), text, font=f, fill=(8, 14, 48, 255), stroke_width=sw, stroke_fill=(8, 14, 48, 255))
    td.text((x, y), text, font=f, fill=stroke + (255,), stroke_width=sw, stroke_fill=stroke + (255,))
    mk = Image.new('L', (W, H), 0); ImageDraw.Draw(mk).text((x, y), text, font=f, fill=255)
    grad = np.zeros((H, W, 4), np.uint8); top, bot = np.array(fill + (255,)), np.array((190, 236, 255, 255))
    k = np.clip((np.arange(H) - y - size * .2) / (size * .9), 0, 1)[:, None, None]
    grad[:] = (top * (1 - k) + bot * k).astype(np.uint8)   # shine: white at the top, cool at the bottom
    t.paste(Image.fromarray(grad, 'RGBA'), (0, 0), mk)
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).text((x, y), text, font=f, fill=stroke + (255,), stroke_width=size // 8, stroke_fill=stroke + (255,))
    return Image.alpha_composite(glow(g, 16, 2), t), x + w

dark = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(dark).rectangle([0, 0, W, 700] if TEXT == 'top' else [0, 1250, W, H], fill=(3, 6, 20, 150))
img = Image.alpha_composite(img, dark.filter(ImageFilter.GaussianBlur(40)))
l1, _ = hook(L1, 132, 1230 + TY, stroke=BLUE)
f2 = 168
while ImageDraw.Draw(Image.new('L', (1, 1))).textlength(L2, font=ImageFont.truetype(FT, f2)) > W - 210: f2 -= 4  # room for the emoji
l2, end2 = hook(L2, f2, 1370 + TY + (168 - f2) // 2, stroke={'pink': PINK, 'cyan': CYAN, 'violet': VIOLET}[GLOW], x=40)
l3, _ = hook(L3, 92, 1580 + TY, fill=CYAN, stroke=(10, 30, 90))
for l in (l1, l2, l3): img = Image.alpha_composite(img, l)
assert end2 + 125 <= W, end2  # the emoji must sit after "?!", never on it
ImageDraw.Draw(img).text((end2 + 8, 1400 + TY), '😳', font=ImageFont.truetype(EMO, 120), embedded_color=True)
f3 = ImageFont.truetype(FT, 92); w3 = ImageDraw.Draw(img).textlength(L3, font=f3)
ImageDraw.Draw(img).text(((W + w3) / 2 + 12, 1590 + TY), '⚡', font=ImageFont.truetype(EMO, 84), embedded_color=True)

img.convert('RGB').save(OUT)
assert img.size == (W, H)
print(OUT, img.size)
