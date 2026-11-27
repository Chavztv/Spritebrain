"""Vertical thumbnail, 1080x1920. Same brand as the 16:9 one: cut-out character, hook text, Chavz Gold grade.
Keeps text out of the top 130 px and bottom 320 px, where phone apps put their own buttons and captions.
Writes renders/thumbnail-9x16.png and a small-size check."""
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage as ndi

W, H = 1080, 1920
# Change for each video. FRAME_T: a moment in the talking clip with a good mouth. Keep CARDS_OK + CARDS_Q at 5 or fewer, or set both to 0 to hide the cards.
FRAME_T = 31.07
HEAD, SUB = '5 TOOLS', 'PARA KAY CLAUDE'
CARDS_OK, CARDS_Q = 3, 2
BAND = ('DALAWA RITO,', 'BAKA HINDI', 'MO KAILANGAN')
INK, ORANGE, RED, CREAM = (38, 33, 27), (196, 98, 45), (192, 57, 43), (255, 248, 236)
F = 'C:/Windows/Fonts/ariblk.ttf'


def fit(d, text, max_w, size):
    """Largest font up to size that keeps the text inside max_w."""
    while d.textlength(text, font=ImageFont.truetype(F, size)) > max_w:
        size -= 2
    return ImageFont.truetype(F, size)


def centred(d, y, text, max_w, size, fill):
    f = fit(d, text, max_w, size)
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)


subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(FRAME_T), '-i', 'assets/lipsync-sprite.mp4', '-frames:v', '1', 'analysis/thumb-char.png'], check=True)
ch = Image.open('analysis/thumb-char.png').convert('RGB')

# Cut out: near-white areas that touch the edge of the clip are background.
a = np.array(ch).min(-1) > 236
lab, _ = ndi.label(a)
edge = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1])
bg = np.isin(lab, [e for e in edge if e])
ch.putalpha(Image.fromarray((~bg * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)))

# Background: warm cream with a soft glow behind the head.
yy, xx = np.mgrid[0:H, 0:W]
glow = np.clip(1 - np.hypot((xx - 540) / 760, (yy - 960) / 980), 0, 1)[..., None]
base = np.array([232, 208, 170]) * (1 - glow) + np.array([255, 246, 228]) * glow
img = Image.fromarray(base.astype('uint8'), 'RGB').convert('RGBA')

# Character, with a white sticker edge and a soft shadow.
s = 0.92
c = ch.resize((int(ch.width * s), int(ch.height * s)), Image.LANCZOS)
x, y = 540 - int(380 * s), 640 - int(17 * s)
edge_a = c.getchannel('A').filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.5))
shadow = Image.new('RGBA', c.size, (70, 45, 20, 0)); shadow.putalpha(edge_a.point(lambda v: int(v * .45)))
img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(18)), (x + 10, y + 16))
sticker = Image.new('RGBA', c.size, (255, 255, 255, 255)); sticker.putalpha(edge_a)
img.paste(sticker, (x, y), sticker)
img.paste(c, (x, y), c)

# Hook.
d = ImageDraw.Draw(img)
centred(d, 140, HEAD, 960, 200, INK)
centred(d, 362, SUB, 940, 84, ORANGE)

# Cards, two of them in question.
n, sz, gap = CARDS_OK + CARDS_Q, 132, 20
x0 = (W - n * sz - (n - 1) * gap) / 2
for i in range(n):
    cx, cy, q = x0 + i * (sz + gap), 500, i >= CARDS_OK
    d.rounded_rectangle([cx, cy, cx + sz, cy + sz], 22, fill=CREAM if q else ORANGE, outline=RED if q else None, width=9 if q else 0)
    t = '?' if q else '\u2713'
    f = ImageFont.truetype(F if q else 'C:/Windows/Fonts/seguisym.ttf', 86)
    b = d.textbbox((0, 0), t, font=f)
    d.text((cx + (sz - b[2] - b[0]) / 2, cy + (sz - b[3] - b[1]) / 2), t, font=f, fill=RED if q else CREAM)

# The catch, in a band across the chest.
d.rounded_rectangle([50, 1330, 1030, 1600], 34, fill=INK)
centred(d, 1348, BAND[0], 900, 88, (255, 194, 122))
centred(d, 1452, BAND[1], 900, 60, CREAM)
centred(d, 1522, BAND[2], 900, 60, CREAM)

img.convert('RGB').save('analysis/thumb-9x16-raw.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'analysis/thumb-9x16-raw.png', '-vf', 'format=gbrp,lut3d=../_chavz-kit/grades/chavz-gold.cube,format=rgb24', '-update', '1', 'renders/thumbnail-9x16.png'], check=True)

# How it looks in a phone grid: full picture next to small size.
t = Image.open('renders/thumbnail-9x16.png')
sheet = Image.new('RGB', (540 + 200, 960), 'white')
sheet.paste(t.resize((540, 960), Image.LANCZOS), (0, 0)); sheet.paste(t.resize((180, 320), Image.LANCZOS), (550, 20))
sheet.save('analysis/thumb-9x16-check.png')
