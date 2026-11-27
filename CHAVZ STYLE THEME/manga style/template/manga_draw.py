"""Shared drawing helpers for manga style: fit(), wrap(), bubble(), sfx()."""
import math, os
HERE = os.path.dirname(os.path.abspath(__file__))
from PIL import Image, ImageDraw, ImageFont

PW, M, G = 1080, 40, 22          # page width, margin, gutter
CW = PW - 2 * M                  # content width
FONT = os.path.join(HERE, "fonts", "komika.ttf")          # manga lettering (Komika Title)
SFX_FONT = os.path.join(HERE, "fonts", "Anton-Regular.ttf")  # sound effects

def fit(img, w, h, focus_y=0.5):
    """Scale to cover w x h and crop around focus_y."""
    s = max(w / img.width, h / img.height)
    im = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = int((im.height - h) * focus_y)
    return im.crop((x, y, x + w, y + h))

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    return lines

def bubble(img, cx, cy, text, tail, size=30, maxw=260, whisper=False):
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT, size)
    lines = wrap(d, text, font, maxw)
    lh = size + 6
    tw = max(d.textlength(l, font=font) for l in lines)
    th = lh * len(lines)
    rx, ry = tw / 2 + 52, th / 2 + 36
    box = (cx - rx, cy - ry, cx + rx, cy + ry)
    # tail: triangle from bubble edge toward the speaker
    tx, ty = tail
    ang = math.atan2(ty - cy, tx - cx)
    perp = ang + math.pi / 2
    bx, by = cx + math.cos(ang) * rx * 0.75, cy + math.sin(ang) * ry * 0.75
    w = 16
    tri = [(bx + math.cos(perp) * w, by + math.sin(perp) * w),
           (bx - math.cos(perp) * w, by - math.sin(perp) * w), (tx, ty)]
    d.polygon(tri, fill="white", outline="black", width=4)
    if whisper:
        d.ellipse(box, fill="white")
        steps = 48
        for i in range(0, steps, 2):  # dashed outline
            a0, a1 = 2 * math.pi * i / steps, 2 * math.pi * (i + 1) / steps
            d.arc(box, math.degrees(a0), math.degrees(a1), fill="black", width=4)
    else:
        d.ellipse(box, fill="white", outline="black", width=4)
    d.polygon([tri[0], tri[1], (bx, by)], fill="white")  # hide seam
    y = cy - th / 2
    for l in lines:
        d.text((cx - d.textlength(l, font=font) / 2, y), l, font=font, fill="black")
        y += lh

def sfx(img, x, y, text, size=86, angle=-12):
    font = ImageFont.truetype(SFX_FONT, size)
    tmp = Image.new("RGBA", (900, 220), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    d.text((20, 20), text, font=font, fill=(255, 214, 64), stroke_width=7, stroke_fill="black")
    tmp = tmp.crop(tmp.getbbox()).rotate(angle, expand=True, resample=Image.BICUBIC)
    img.paste(tmp, (x, y), tmp)

