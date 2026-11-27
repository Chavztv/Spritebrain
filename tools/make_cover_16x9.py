"""YouTube thumbnail in the DEFAULT style F, 16:9 (1280x720): yellow/black brand stripes, a real screen of the video
(right, tilted, black frame), Teng's BIG reaction face (left), and a black band with two bold lines (white + gold).
Same look as tools/make_cover.py (9:16 reels). Free, local.

  python tools/make_cover_16x9.py <HQ.mp4> <sec> <x0,y0,x1,y1> "<LINE 1>" "<LINE 2>" <out.png> [pose=surprised] [logo=<stock/logos/x.png>]

- pose: surprised, thinking, point-up, arms-crossed, facepalm, sad, shrug. Vary it every video. No big toothy grin.
- Keep the two lines short (2-4 words each): YouTube shows thumbnails small.
"""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H = 1280, 720
SB = 'I:/SPRITEBRAIN/'
ANT = SB + 'projects/chavzloop-008-kino/film/fonts/Anton-Regular.ttf'
GOLD, GOLD2, INK = (255, 210, 63), (245, 196, 40), (17, 17, 17)
HQ, SEC, CROP, L1, L2, OUT = sys.argv[1:7]
OPT = dict(a.split('=', 1) for a in sys.argv[7:])
POSE = OPT.get('pose', 'surprised')
fp = os.path.join(tempfile.gettempdir(), 'mc16_frame.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', SEC, '-i', HQ, '-frames:v', '1', fp], check=True)
SCREEN = Image.open(fp).convert('RGB').crop(tuple(int(v) for v in CROP.split(',')))

def glow(layer, r):
    g = layer.filter(ImageFilter.GaussianBlur(r)); return ImageChops.add(g, g)

img = Image.new('RGBA', (W, H), GOLD + (255,)); d = ImageDraw.Draw(img)
for k in range(-6, 20): d.polygon([(k * 120, 0), (k * 120 + 52, 0), (k * 120 - 300, H), (k * 120 - 352, H)], fill=GOLD2 + (255,))

# right: the video's real screen, tilted, black frame + glow
pw, ph = 640, int(640 * SCREEN.height / SCREEN.width)
f = Image.new('RGBA', (pw + 32, ph + 32), (0, 0, 0, 0)); ImageDraw.Draw(f).rounded_rectangle([3, 3, pw + 28, ph + 28], 20, outline=INK + (255,), width=8)
f.alpha_composite(SCREEN.resize((pw, ph)).convert('RGBA'), (16, 16)); f = f.rotate(-4, resample=Image.BICUBIC, expand=True)
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.alpha_composite(f, (W - f.width - 20, 30))
img = Image.alpha_composite(Image.alpha_composite(img, glow(lay, 20)), lay)
if 'logo' in OPT:   # a real logo card on the screen's corner
    lg = Image.open(OPT['logo']).convert('RGBA'); lh = 70; lg = lg.resize((int(lg.width * lh / lg.height), lh), Image.LANCZOS)
    card = Image.new('RGBA', (lg.width + 40, lh + 40), (0, 0, 0, 0)); ImageDraw.Draw(card).rounded_rectangle([0, 0, card.width - 1, card.height - 1], 18, fill=(255, 255, 255, 255))
    card.alpha_composite(lg, (20, 20)); img.alpha_composite(card, (W - card.width - 50, 40))

# left: the BIG reaction face, white sticker edge, dark rim
spr = Image.open(SB + f'character/library/poses/{POSE}.png').convert('RGBA'); sh = 980
spr = spr.resize((int(spr.width * sh / spr.height), sh), Image.LANCZOS).crop((0, 0, spr.width * sh // spr.height, 470))
a = Image.new('L', (spr.width + 30, spr.height + 30), 0); a.paste(spr.split()[3], (15, 15)); a = a.filter(ImageFilter.MaxFilter(13))
face = Image.new('RGBA', a.size, (0, 0, 0, 0)); face.paste((255, 255, 255, 255), (0, 0), a); face.alpha_composite(spr, (15, 15))
rim = Image.new('RGBA', a.size, (0, 0, 0, 0)); rim.paste(INK + (255,), (0, 0), a.filter(ImageFilter.MaxFilter(7)))
fx, fy = 30, 40
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.alpha_composite(rim, (fx, fy))
img = Image.alpha_composite(img, glow(lay, 18)); img.alpha_composite(face, (fx, fy))

# bottom: black band (hides where the face is cut) + two lines
blk = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(blk).polygon([(0, 470), (W, 430), (W, H), (0, H)], fill=INK + (255,))
img = Image.alpha_composite(img, blk)
def line(img, s, size, x, y, fill, maxw):
    fnt = ImageFont.truetype(ANT, size); t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(t)
    while dd.textlength(s, font=fnt) > maxw: size -= 4; fnt = ImageFont.truetype(ANT, size)
    dd.text((x, y), s, font=fnt, fill=fill + (255,), stroke_width=max(5, size // 14), stroke_fill=INK + (255,))
    return Image.alpha_composite(img, t), dd.textbbox((x, y), s, font=fnt, stroke_width=max(5, size // 14))
img, b1 = line(img, L1, 76, 40, 470, (255, 255, 255), W - 80)
img, b2 = line(img, L2, 112, 40, 552, GOLD, W - 80)
assert b1[2] <= W and b2[2] <= W and b2[3] <= H, (b1, b2)   # words stay inside the thumbnail
img.convert('RGB').save(OUT); print(OUT, img.size)
