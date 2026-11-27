"""Facebook Reel cover for chavzloop-002, 1080x1920, in the approved Chavz 9:16 thumbnail look
(cream glow, cut-out character with white sticker edge, Arial Black hook, dark band, Chavz Gold grade).
Character = the real sprite, thumbs-up pose. Text stays out of the top 130 px and bottom 320 px.
Writes cover.png and analysis/cover-check.png."""
import os, shutil, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage as ndi

W, H = 1080, 1920
HEAD, SUB = 'IISANG UTAK', 'PART 2 · LAHAT NG REEL KO'
BAND = ('SPRITE BRAIN', 'ISANG FOLDER, LAHAT NANDITO', 'CHARACTER · BOSES · RULES')
POSE = r'F:\dante\CLAUDE\chavzloop\poses\kits\point\character\base.png'
LUT = r'F:\dante\CLAUDE\herk-edit-kit\video-projects\_chavz-kit\grades\chavz-gold.cube'
INK, ORANGE, CREAM = (38, 33, 27), (196, 98, 45), (255, 248, 236)
F = 'C:/Windows/Fonts/ariblk.ttf'
os.makedirs('analysis', exist_ok=True)


def fit(d, text, max_w, size):
    while d.textlength(text, font=ImageFont.truetype(F, size)) > max_w:
        size -= 2
    return ImageFont.truetype(F, size)


def centred(d, y, text, max_w, size, fill):
    f = fit(d, text, max_w, size)
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)


ch = Image.open(POSE).convert('RGB')
a = np.array(ch).min(-1) > 215
lab, _ = ndi.label(a)
edge = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1])
bg = np.isin(lab, [e for e in edge if e])
fg = ndi.binary_opening(~bg, iterations=3)          # drop thin stray lines left by the pose kit paste
fl, n = ndi.label(fg)
fg = fl == (1 + np.argmax(ndi.sum(fg, fl, range(1, n + 1))))   # keep only the body
fg = ndi.binary_dilation(fg, iterations=3) & ~bg
ch.putalpha(Image.fromarray((fg * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)))
ch = ch.crop(ch.getchannel('A').getbbox())

yy, xx = np.mgrid[0:H, 0:W]
glow = np.clip(1 - np.hypot((xx - 540) / 760, (yy - 900) / 980), 0, 1)[..., None]
base = np.array([232, 208, 170]) * (1 - glow) + np.array([255, 246, 228]) * glow
img = Image.fromarray(base.astype('uint8'), 'RGB').convert('RGBA')

th = 860
c = ch.resize((int(ch.width * th / ch.height), th), Image.LANCZOS)
x, y = (W - c.width) // 2, 1360 - th
edge_a = c.getchannel('A').filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.5))
P = 80   # padding so the blurred shadow is not cut off at the sprite's box
sa = Image.new('L', (c.width + 2 * P, c.height + 2 * P), 0); sa.paste(edge_a.point(lambda v: int(v * .45)), (P, P))
shadow = Image.new('RGBA', sa.size, (70, 45, 20, 0)); shadow.putalpha(sa.filter(ImageFilter.GaussianBlur(18)))
img.alpha_composite(shadow, (x + 10 - P, y + 16 - P))
sticker = Image.new('RGBA', c.size, (255, 255, 255, 255)); sticker.putalpha(edge_a)
img.paste(sticker, (x, y), sticker)
img.paste(c, (x, y), c)

d = ImageDraw.Draw(img)
centred(d, 150, HEAD, 980, 150, INK)
centred(d, 330, SUB, 900, 84, ORANGE)

d.rounded_rectangle([50, 1340, 1030, 1590], 34, fill=INK)
centred(d, 1360, BAND[0], 900, 92, (255, 194, 122))
centred(d, 1470, BAND[1], 900, 56, CREAM)
centred(d, 1530, BAND[2], 900, 44, CREAM)

img.convert('RGB').save('analysis/cover-raw.png')
shutil.copy(LUT, 'analysis/gold.cube')   # ffmpeg lut3d breaks on drive-letter paths
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'analysis/cover-raw.png', '-vf',
                'format=gbrp,lut3d=analysis/gold.cube,format=rgb24', '-update', '1', 'cover.png'], check=True)

t = Image.open('cover.png')
sheet = Image.new('RGB', (540 + 200, 960), 'white')
sheet.paste(t.resize((540, 960), Image.LANCZOS), (0, 0)); sheet.paste(t.resize((180, 320), Image.LANCZOS), (550, 20))
sheet.save('analysis/cover-check.png')
print('cover.png', t.size)
