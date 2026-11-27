"""YouTube banner v3 (2026-11-22, niche = business & tech stories): English, US audience, style F colours. 2560x1440; everything important sits inside
YouTube's safe area (1546x423, centred), the rest is decoration that TV/desktop may show. Writes youtube-banner-v3.png."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H = 2560, 1440
SX0, SY0, SX1, SY1 = (W - 1546) // 2, (H - 423) // 2, (W + 1546) // 2, (H + 423) // 2   # safe area
GOLD, GOLD2, INK = (255, 210, 63), (245, 196, 40), (17, 17, 17)
ANT = 'I:/SPRITEBRAIN/projects/chavzloop-008-kino/film/fonts/Anton-Regular.ttf'

img = Image.new('RGB', (W, H), GOLD); d = ImageDraw.Draw(img)
for k in range(-10, 30): d.polygon([(k * 180, 0), (k * 180 + 80, 0), (k * 180 - 820, H), (k * 180 - 900, H)], fill=GOLD2)
d.polygon([(0, SY1 + 120), (W, SY1 + 40), (W, H), (0, H)], fill=INK)                     # black band, like the covers

# the Facebook page photo in a round frame, left side of the safe area
ph = Image.open('I:/SPRITEBRAIN/brand/profile-fbpage.jpg').convert('RGB'); s = 400
ph = ph.resize((s, s), Image.LANCZOS)
m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).ellipse([0, 0, s - 1, s - 1], fill=255)
cx, cy = SX0 + 40, SY0 + 12
ring = Image.new('L', (s + 28, s + 28), 0); ImageDraw.Draw(ring).ellipse([0, 0, s + 27, s + 27], fill=255)
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.paste((0, 0, 0, 120), (cx + 4, cy + 14), ring)
img = Image.alpha_composite(img.convert('RGBA'), sh.filter(ImageFilter.GaussianBlur(14))).convert('RGB')
img.paste(INK, (cx - 14, cy - 14), ring); img.paste(ph, (cx, cy), m)

def text(s, size, x, y, fill, stroke=0):
    f = ImageFont.truetype(ANT, size)
    ImageDraw.Draw(img).text((x, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=INK)
    return ImageDraw.Draw(img).textbbox((x, y), s, font=f, stroke_width=stroke)

tx = cx + s + 70
b1 = text('CHAVZ', 230, tx, SY0 - 20, (255, 255, 255), stroke=12)
b2 = text('BUSINESS & TECH STORIES. NO HYPE.', 76, tx + 6, b1[3] + 10, INK)
assert b1[2] <= SX1 and b2[2] <= SX1, (b1, b2)   # the words stay inside YouTube's safe area
img.save('I:/SPRITEBRAIN/brand/youtube-banner-v3.png'); print('youtube-banner-v3.png', img.size)
