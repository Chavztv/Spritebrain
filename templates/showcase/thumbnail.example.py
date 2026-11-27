"""Thumbnail, 1280x720. Character cut out of the talking clip, hook text, Chavz Gold grade. Writes renders/thumbnail.png and a small-size check."""
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage as ndi

W, H = 1920, 1080
# Change for each video. FRAME_T: a moment in the talking clip with a good mouth. Keep CARDS_OK + CARDS_Q at 5 or fewer, or set both to 0 to hide the cards.
FRAME_T = 31.07
HEAD, SUB = '5 TOOLS', 'PARA KAY CLAUDE'
CARDS_OK, CARDS_Q = 3, 2
BAND = ('DALAWA RITO,', 'BAKA HINDI', 'MO KAILANGAN')
INK, ORANGE, RED, CREAM = (38, 33, 27), (196, 98, 45), (192, 57, 43), (255, 248, 236)
F = 'C:/Windows/Fonts/ariblk.ttf'

subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(FRAME_T), '-i', 'assets/lipsync-sprite.mp4', '-frames:v', '1', 'analysis/thumb-char.png'], check=True)
ch = Image.open('analysis/thumb-char.png').convert('RGB')

# Cut out: near-white areas that touch the edge of the clip are background.
a = np.array(ch).min(-1) > 236
lab, _ = ndi.label(a)
edge = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1])
bg = np.isin(lab, [e for e in edge if e])
alpha = Image.fromarray((~bg * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
ch.putalpha(alpha)

# Background: warm cream with a soft glow behind the head.
yy, xx = np.mgrid[0:H, 0:W]
glow = np.clip(1 - np.hypot((xx - 1420) / 900, (yy - 430) / 760), 0, 1)[..., None]
base = np.array([232, 208, 170]) * (1 - glow) + np.array([255, 246, 228]) * glow
img = Image.fromarray(base.astype('uint8'), 'RGB').convert('RGBA')
d = ImageDraw.Draw(img)


# Character, with a white sticker edge.
s = 1.24
c = ch.resize((int(ch.width * s), int(ch.height * s)), Image.LANCZOS)
x, y = 1450 - int(378 * s), 34 - int(17 * s)
edge_a = c.getchannel('A').filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1.5))
shadow = Image.new('RGBA', c.size, (70, 45, 20, 0)); shadow.putalpha(edge_a.point(lambda v: v * .45))
img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(18)), (max(x + 10, 0), max(y + 16, 0)) if x >= 0 and y >= 0 else (0, 0)) if x >= 0 and y >= 0 else None
sticker = Image.new('RGBA', c.size, (255, 255, 255, 255)); sticker.putalpha(edge_a)
img.paste(sticker, (x, y), sticker)
img.paste(c, (x, y), c)

# Hook.
d = ImageDraw.Draw(img)
d.text((70, 96), HEAD, font=ImageFont.truetype(F, 190), fill=INK)
d.text((74, 318), SUB, font=ImageFont.truetype(F, 74), fill=ORANGE)

# Five cards, two of them in question.
for i in range(CARDS_OK + CARDS_Q):
    x0, y0, sz = 74 + i * 166, 448, 146
    q = i >= CARDS_OK
    d.rounded_rectangle([x0, y0, x0 + sz, y0 + sz], 24, fill=CREAM if q else ORANGE, outline=RED if q else None, width=10 if q else 0)
    t = '?' if q else '\u2713'
    f = ImageFont.truetype(F if q else 'C:/Windows/Fonts/seguisym.ttf', 96)
    b = d.textbbox((0, 0), t, font=f)
    d.text((x0 + (sz - b[2] - b[0]) / 2, y0 + (sz - b[3] - b[1]) / 2), t, font=f, fill=RED if q else CREAM)

# The catch, in a band.
d.rounded_rectangle([60, 650, 1010, 960], 34, fill=INK)
d.text((104, 672), BAND[0], font=ImageFont.truetype(F, 84), fill=(255, 194, 122))
d.text((104, 778), BAND[1], font=ImageFont.truetype(F, 66), fill=CREAM)
d.text((104, 862), BAND[2], font=ImageFont.truetype(F, 66), fill=CREAM)

img.convert('RGB').save('analysis/thumb-raw.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'analysis/thumb-raw.png', '-vf', 'format=gbrp,lut3d=../_chavz-kit/grades/chavz-gold.cube,scale=1280:720:flags=lanczos,format=rgb24', '-update', '1', 'renders/thumbnail.png'], check=True)

# How it looks on a phone feed: full size next to small size.
t = Image.open('renders/thumbnail.png')
sheet = Image.new('RGB', (1280 + 340, 720), 'white')
sheet.paste(t, (0, 0)); sheet.paste(t.resize((320, 180), Image.LANCZOS), (1290, 20))
sheet.save('analysis/thumb-check.png')
