"""DEFAULT Chavz reel cover = style "F" (Teng loved it, 2026-11-19): yellow/black brand stripes, a real screen of the video
(top right), optionally a crossed-out "old way" VS it (top left), Teng's BIG reaction face in the middle, and a black band
with two bold lines (red + ❌ / yellow + ✅). 1080x1920, free, local.

  python tools/make_cover.py <HQ.mp4> <sec> <x0,y0,x1,y1> "<RED LINE>" "<YELLOW LINE>" <out.png> [pose=surprised] [left=timeline|<image>]

- left=…  → versus layout (the left thing gets a red ✗, "VS", the video's screen gets ✅). Without it: single layout,
  the video's screen bigger at the top, no VS, and the lines get 🤯 / ⚡ instead of ❌ / ✅.
- pose: a reaction from character/library/poses that reads well as a big face — surprised, thinking, point-up,
  arms-crossed, facepalm, sad, shrug. Vary it every video (never twice in a row). No big toothy grin.
"""
import os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H = 1080, 1920
SB = 'I:/SPRITEBRAIN/'
ANT = SB + 'projects/chavzloop-008-kino/film/fonts/Anton-Regular.ttf'
EMO = 'C:/Windows/Fonts/seguiemj.ttf'
GOLD, GOLD2, INK, RED = (255, 210, 63), (245, 196, 40), (17, 17, 17), (235, 52, 52)
HQ, SEC, CROP, RED_LINE, GOLD_LINE, OUT = sys.argv[1:7]
OPT = dict(a.split('=', 1) for a in sys.argv[7:])
POSE, LEFT = OPT.get('pose', 'surprised'), OPT.get('left')
fp = os.path.join(tempfile.gettempdir(), 'mc_frame.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', SEC, '-i', HQ, '-frames:v', '1', fp], check=True)
SCREEN = Image.open(fp).convert('RGB').crop(tuple(int(v) for v in CROP.split(',')))

def glow(layer, r):
    g = layer.filter(ImageFilter.GaussianBlur(r)); return ImageChops.add(g, g)

def panel(img, src, w, h, x, y, ang, col):
    p = src.resize((w, h)).convert('RGBA')
    f = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); ImageDraw.Draw(f).rounded_rectangle([4, 4, w + 36, h + 36], 24, outline=col + (255,), width=8)
    f.alpha_composite(p, (20, 20)); f = f.rotate(ang, resample=Image.BICUBIC, expand=True)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.alpha_composite(f, (x, y))
    return Image.alpha_composite(Image.alpha_composite(img, glow(lay, 26)), lay)

def line(img, s, size, y, fill):
    f = ImageFont.truetype(ANT, size); t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    while d.textlength(s, font=f) > W - 220: size -= 6; f = ImageFont.truetype(ANT, size)   # room for the emoji
    w = d.textlength(s, font=f); x = (W - w) / 2 - 40
    d.text((x, y), s, font=f, fill=fill + (255,), stroke_width=max(6, size // 14), stroke_fill=INK + (255,))
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).text((x, y), s, font=f, fill=INK + (255,), stroke_width=size // 8, stroke_fill=INK + (255,))
    return Image.alpha_composite(Image.alpha_composite(img, glow(g, 16)), t), x + w, size

def emoji(img, ch, size, x, y): ImageDraw.Draw(img).text((x, y), ch, font=ImageFont.truetype(EMO, size), embedded_color=True)

# background: brand yellow with soft diagonal stripes
img = Image.new('RGBA', (W, H), GOLD + (255,)); d = ImageDraw.Draw(img)
for k in range(-6, 14): d.polygon([(k * 160, 0), (k * 160 + 70, 0), (k * 160 - 560, H), (k * 160 - 630, H)], fill=GOLD2 + (255,))

# top: the video's real screen (✅), with or without the crossed-out "old way" VS it
if LEFT:
    if LEFT == 'timeline':  # a plain editing timeline, drawn (no app brand), in dull red
        tl = Image.new('RGB', (480, 420), (28, 28, 34)); td = ImageDraw.Draw(tl)
        for r, xs in enumerate([[(20, 150), (170, 330), (350, 460)], [(20, 210), (230, 460)], [(20, 300), (320, 460)], [(60, 260)]]):
            for a, b in xs: td.rounded_rectangle([a, 60 + r * 85, b, 120 + r * 85], 8, fill=(150, 150, 150))
        td.line([(240, 30), (240, 410)], fill=(220, 220, 220), width=4)
        left = tl
    else:
        left = Image.open(LEFT).convert('RGB')
    left = Image.fromarray((np.asarray(left.convert('L'))[..., None] * np.array([1, .55, .55])).astype(np.uint8))
    img = panel(img, left, 430, 380, 20, 200, 6, (120, 40, 40))
    img = panel(img, SCREEN, 470, 420, 560, 170, -6, INK)
    x = Image.new('RGBA', (W, H), (0, 0, 0, 0)); xd = ImageDraw.Draw(x)
    xd.line([(70, 270), (460, 620)], fill=RED + (255,), width=34); xd.line([(460, 270), (70, 620)], fill=RED + (255,), width=34)
    img = Image.alpha_composite(img, x); emoji(img, '✅', 130, 880, 590)
    f = ImageFont.truetype(ANT, 150); vs = Image.new('RGBA', (W, H), (0, 0, 0, 0)); vd = ImageDraw.Draw(vs)
    vd.text(((W - vd.textlength('VS', font=f)) / 2, 350), 'VS', font=f, fill=(255, 255, 255, 255), stroke_width=10, stroke_fill=INK + (255,))
    img = Image.alpha_composite(img, vs)
else:
    img = panel(img, SCREEN, 640, 560, 200, 110, -5, INK)

# middle: the BIG reaction face (head + hands), white sticker edge, dark rim
spr = Image.open(SB + f'character/library/poses/{POSE}.png').convert('RGBA'); sh = 1700
spr = spr.resize((int(spr.width * sh / spr.height), sh), Image.LANCZOS).crop((0, 0, spr.width * sh // spr.height, 960))
a = Image.new('L', (spr.width + 40, spr.height + 40), 0); a.paste(spr.split()[3], (20, 20)); a = a.filter(ImageFilter.MaxFilter(17))
face = Image.new('RGBA', a.size, (0, 0, 0, 0)); face.paste((255, 255, 255, 255), (0, 0), a); face.alpha_composite(spr, (20, 20))
rim = Image.new('RGBA', a.size, (0, 0, 0, 0)); rim.paste(INK + (255,), (0, 0), a.filter(ImageFilter.MaxFilter(9)))
fx, fy = (W - face.width) // 2, 600
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.alpha_composite(rim, (fx, fy))
img = Image.alpha_composite(img, glow(lay, 22)); img.alpha_composite(face, (fx, fy))

# bottom: black band (hides where the face is cut) + the two lines
blk = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(blk).polygon([(0, 1500), (W, 1440), (W, 1860), (0, 1900)], fill=INK + (255,))
img = Image.alpha_composite(img, blk)
img, e1, s1 = line(img, RED_LINE, 110, 1490, (255, 120, 120) if LEFT else (255, 255, 255));  # red only means "wrong" in versus emoji(img, '❌' if LEFT else '🤯', 80, e1 + 14, 1510)
img, e2, s2 = line(img, GOLD_LINE, 170, 1620, GOLD); emoji(img, '✅' if LEFT else '⚡', 110, e2 + 14, 1620 + s2 // 4)
assert e1 + 100 <= W and e2 + 125 <= W, (e1, e2)  # emojis stay on screen, after the words
img.convert('RGB').save(OUT); print(OUT, img.size)
