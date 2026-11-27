"""Social profile images: profile picture, Facebook cover, YouTube banner. Run from this folder. Chavz Gold grade, same look as the thumbnails."""
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage as ndi

NAME, TAG = 'CHAVZ', 'Walang hype. Sa Taglish.'
INK, ORANGE = (38, 33, 27), (196, 98, 45)
F = 'C:/Windows/Fonts/ariblk.ttf'

ch = Image.open('../../claude-connectors-showcase/analysis/thumb-char.png').convert('RGB')
a = np.array(ch).min(-1) > 236
lab, _ = ndi.label(a)
edge = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1])
ch.putalpha(Image.fromarray((~np.isin(lab, [e for e in edge if e]) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)))


def canvas(w, h, gx, gy):
    yy, xx = np.mgrid[0:h, 0:w]
    glow = np.clip(1 - np.hypot((xx - gx) / (w * .62), (yy - gy) / (h * .9)), 0, 1)[..., None]
    base = np.array([232, 208, 170]) * (1 - glow) + np.array([255, 246, 228]) * glow
    return Image.fromarray(base.astype('uint8'), 'RGB').convert('RGBA')


def put(img, s, cx, top):
    c = ch.resize((int(ch.width * s), int(ch.height * s)), Image.LANCZOS)
    x, y = cx - int(380 * s), top - int(17 * s)
    e = c.getchannel('A').filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.5))
    st = Image.new('RGBA', c.size, (255, 255, 255, 255)); st.putalpha(e)
    img.paste(st, (x, y), st)
    img.paste(c, (x, y), c)


def save(img, name):
    raw = f'_{name}-raw.png'
    img.convert('RGB').save(raw)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-vf', 'format=gbrp,lut3d=../grades/chavz-gold.cube,format=rgb24', '-update', '1', f'{name}.png'], check=True)


# Profile picture: everything inside the circle apps crop to.
p = canvas(1080, 1080, 540, 500)
put(p, 1.16, 540, 120)
save(p, 'profile-picture')

# Facebook cover: kept inside the middle, because phones crop the sides and the profile picture covers the lower left.
c = canvas(1640, 624, 1205, 300)
put(c, .62, 1205, 60)
d = ImageDraw.Draw(c)
d.text((385, 120), NAME, font=ImageFont.truetype(F, 150), fill=INK)
d.text((391, 320), TAG, font=ImageFont.truetype(F, 42), fill=ORANGE)
save(c, 'facebook-cover')

# YouTube banner: all content inside the middle 1546x423 area that shows on every device.
b = canvas(2560, 1440, 1790, 720)
put(b, .5, 1820, 530)
d = ImageDraw.Draw(b)
d.text((590, 545), NAME, font=ImageFont.truetype(F, 170), fill=INK)
d.text((596, 775), TAG, font=ImageFont.truetype(F, 54), fill=ORANGE)
save(b, 'youtube-banner')

# Check sheet with the crops each app applies.
sheet = Image.new('RGB', (1600, 860), 'white')
pp = Image.open('profile-picture.png').resize((300, 300), Image.LANCZOS)
m = Image.new('L', (300, 300), 0); ImageDraw.Draw(m).ellipse([0, 0, 299, 299], fill=255)
sheet.paste(pp, (20, 20), m)
sheet.paste(Image.open('facebook-cover.png').resize((1220, 464), Image.LANCZOS), (360, 20))
bb = Image.open('youtube-banner.png')
sheet.paste(bb.resize((640, 360), Image.LANCZOS), (20, 490))
sheet.paste(bb.crop((507, 508, 2053, 932)).resize((900, 247), Image.LANCZOS), (680, 520))
sheet.save('_check.png')
