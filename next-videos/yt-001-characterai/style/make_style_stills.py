"""YT long-form style trials (2026-11-22): 3 looks for the same moment (Chapter 3, "$2.7B deal that wasn't a purchase").
1920x1080 stills only, nothing rendered. A = CASE FILE, B = LEDGER, C = NIGHT DESK. Writes style-A/B/C.png + sheet.jpg."""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SB = 'I:/SPRITEBRAIN/'; OUT = os.path.dirname(os.path.abspath(__file__))
FT = SB + 'projects/chavzloop-008-kino/film/fonts/'
W, H = 1920, 1080
VIOLET, GOLD, INK, WHITE, RED, PAPER = (124, 58, 237), (255, 210, 63), (17, 17, 17), (255, 255, 255), (220, 38, 38), (236, 226, 204)
F = lambda n, s: ImageFont.truetype(FT + n, s)

def pose(name, h):
    p = Image.open(SB + f'character/library/poses/{name}.png').convert('RGBA')
    return p.resize((int(p.width * h / p.height), h), Image.LANCZOS)

def put_chavz(img, name, h, x, y, glow=None):
    p = pose(name, h)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); a = p.split()[3]
    sh.paste((0, 0, 0, 150) if not glow else glow + (170,), (x + 10, y + 16), a)
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    img.alpha_composite(p, (x, y))
    return (x, y, x + p.width, y + p.height)

def text(d, xy, s, font, fill, **k):
    d.text(xy, s, font=font, fill=fill, **k); return d.textbbox(xy, s, font=font, **{a: b for a, b in k.items() if a != 'fill'})

def clear(box, chavz):  # rule 13: Chavz never covers words
    return box[2] <= chavz[0] or box[0] >= chavz[2] or box[3] <= chavz[1] or box[1] >= chavz[3]

# ---------- A: CASE FILE (dark desk, paper cards, stamp, red string) ----------
def style_a():
    img = Image.new('RGBA', (W, H), (28, 24, 32)); d = ImageDraw.Draw(img)
    for y in range(0, H, 6): d.line([(0, y), (W, y)], fill=(32, 27, 37))           # wood-ish grain
    def card(x, y, w, h, rot, lines, stamp=None):
        c = Image.new('RGBA', (w, h), PAPER + (255,)); cd = ImageDraw.Draw(c)
        cd.rectangle([0, 0, w - 1, 46], fill=(214, 200, 170)); cd.text((18, 8), 'FILE  CH-03', font=F('SpaceMono-Bold.ttf', 26), fill=(90, 70, 50))
        yy = 70
        for s, f, col in lines: cd.text((24, yy), s, font=f, fill=col); yy += f.size + 14
        if stamp:
            st = Image.new('RGBA', (w, 140), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
            sd.rounded_rectangle([6, 6, w - 60, 120], 10, outline=RED + (230,), width=7)
            sd.text((26, 22), stamp, font=F('Anton-Regular.ttf', 66), fill=RED + (230,))
            c.alpha_composite(st.rotate(-6, expand=False), (10, h - 170))
        c = c.rotate(rot, expand=True, resample=Image.BICUBIC)
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.paste((0, 0, 0, 160), (x + 14, y + 20), c.split()[3])
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16))); img.alpha_composite(c, (x, y))
    card(90, 150, 760, 560, 2, [('GOOGLE  x  CHARACTER.AI', F('SpaceMono-Bold.ttf', 34), INK), ('AUGUST 2024', F('SpaceMono-Bold.ttf', 30), (110, 90, 70)),
                                ('$2.7B', F('Anton-Regular.ttf', 190), INK)], stamp='LICENSED, NOT BOUGHT')
    card(880, 420, 560, 420, -4, [('WHAT GOOGLE GOT', F('SpaceMono-Bold.ttf', 30), INK), ('1. A license (non-exclusive)', F('SpaceMono-Bold.ttf', 28), INK),
                                  ('2. The founders', F('SpaceMono-Bold.ttf', 28), INK), ('3. Their research team', F('SpaceMono-Bold.ttf', 28), INK),
                                  ('NOT: the company', F('SpaceMono-Bold.ttf', 30), RED)])
    d = ImageDraw.Draw(img)
    d.line([(800, 200), (1060, 480)], fill=RED, width=5); [d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(200, 30, 30)) for x, y in [(800, 200), (1060, 480)]]
    t = text(d, (90, 900), 'CHAPTER 3', F('SpaceMono-Bold.ttf', 34), GOLD)
    t2 = text(d, (90, 945), 'THE DEAL THAT WASN\'T A PURCHASE', F('Anton-Regular.ttf', 82), WHITE)
    ch = put_chavz(img, 'point-up', 900, 1500, 190)
    assert clear(t2, ch), 'A: Chavz covers title'
    return img

# ---------- B: LEDGER (clean cream, huge numbers, gold/black, Vox-like) ----------
def style_b():
    img = Image.new('RGBA', (W, H), (247, 243, 235)); d = ImageDraw.Draw(img)
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(238, 233, 223))
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(238, 233, 223))
    text(d, (110, 60), '03  ·  THE DEAL THAT WASN\'T A PURCHASE', F('SpaceMono-Bold.ttf', 34), VIOLET)
    # two bars: $2.7B vs $20M (true scale: 20M is 0.74% of 2.7B → a sliver)
    base, top = 900, 300; bw = 300
    d.rectangle([150, top, 150 + bw, base], fill=INK); d.rectangle([150, top, 150 + bw, top + 18], fill=GOLD)
    h20 = max(6, int((base - top) * 20 / 2700))
    d.rectangle([620, base - h20, 620 + bw, base], fill=RED)
    text(d, (150, top - 10 - 150), '$2.7B', F('Anton-Regular.ttf', 150), INK)
    text(d, (620, base - h20 - 170), '$20M', F('Anton-Regular.ttf', 150), RED)
    text(d, (150, base + 24), 'GOOGLE, 2024', F('SpaceMono-Bold.ttf', 34), INK)
    text(d, (620, base + 24), 'DISNEY BID, 2026', F('SpaceMono-Bold.ttf', 34), INK)
    t = text(d, (880, 330), 'Same company.', F('Anton-Regular.ttf', 74), INK)
    t2 = text(d, (880, 420), 'Two years apart.', F('Anton-Regular.ttf', 74), INK)
    text(d, (880, 540), 'bars drawn to true scale', F('SpaceMono-Bold.ttf', 26), (130, 120, 110))
    ch = put_chavz(img, 'explain', 780, 1420, 300)
    assert clear(t2, ch) and clear(t, ch), 'B: Chavz covers words'
    return img

# ---------- C: NIGHT DESK (deep violet, glow, headline ticker, chapter card) ----------
def style_c():
    img = Image.new('RGBA', (W, H), (14, 8, 30)); d = ImageDraw.Draw(img)
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    gd.ellipse([1150, 50, 2050, 1050], fill=VIOLET + (150,)); img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(160)))
    d = ImageDraw.Draw(img)
    text(d, (110, 150), 'CHAPTER 3', F('SpaceMono-Bold.ttf', 36), GOLD)
    a = text(d, (104, 200), 'THE DEAL', F('Anton-Regular.ttf', 170), WHITE)
    b = text(d, (104, 380), 'THAT WASN\'T', F('Anton-Regular.ttf', 170), WHITE)
    c = text(d, (104, 560), 'A PURCHASE', F('Anton-Regular.ttf', 170), GOLD)
    d.rectangle([110, 770, 1060, 776], fill=VIOLET)
    text(d, (110, 800), 'Google paid ~$2.7B for a license and the founders.', F('SpaceMono-Bold.ttf', 30), (220, 210, 255))
    text(d, (110, 845), 'It never bought Character.AI.', F('SpaceMono-Bold.ttf', 30), (220, 210, 255))
    d.rectangle([0, H - 80, W, H], fill=GOLD)                                              # ticker
    text(d, (30, H - 66), 'AUG 2024  $2.7B DEAL   ///   OCT 2026  CHAPTER 11   ///   DISNEY BID  $20M   ///   39 STATES + DC OBJECT', F('SpaceMono-Bold.ttf', 32), INK)
    ch = put_chavz(img, 'thinking', 880, 1380, 110, glow=VIOLET)
    assert all(clear(x, ch) for x in (a, b, c)), 'C: Chavz covers title'
    return img

outs = []
for n, fn in (('A', style_a), ('B', style_b), ('C', style_c)):
    im = fn().convert('RGB'); p = os.path.join(OUT, f'style-{n}.png'); im.save(p); outs.append(im); print('wrote', p)
sheet = Image.new('RGB', (W, H + 40), (255, 255, 255))
for i, im in enumerate(outs):
    t = im.resize((W // 2 - 20, H // 2 - 11)); sheet.paste(t, ((i % 2) * (W // 2) + 10, (i // 2) * (H // 2 + 10) + 10))
ImageDraw.Draw(sheet).text((W // 2 + 40, H // 2 + 200), 'A  CASE FILE\nB  LEDGER\nC  NIGHT DESK', font=F('Anton-Regular.ttf', 90), fill=INK)
sheet.save(os.path.join(OUT, 'sheet.jpg'), quality=88); print('sheet ok')
