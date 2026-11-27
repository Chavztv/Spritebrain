"""Motion manga reel (1080x1920). Run inside a folder with p1.jpg..p5.jpg.
Each panel sits on a blurred copy of itself, the camera pushes in, speech
bubbles pop in, rain falls on the night panels, panel 4 shakes on the SFX.
Usage: python3 motion.py [timing.json] [audio.wav]
Without timing.json, shot lengths are estimated; with it, they follow the voices."""
import json, math, random, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from manga_draw import bubble, sfx, FONT, SFX_FONT  # reuse the page's bubble/SFX drawing

W, H, FPS = 1080, 1920, 30
OUT = os.path.join(os.getcwd(), "mframes")
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    os.remove(os.path.join(OUT, f))

P = {i: Image.open(f"p{i}.jpg").convert("RGB") for i in range(1, 6)}

# shot: panel, duration, bubble spec (in panel pixel coords), extras
SHOTS = [
    dict(p=1, dur=4.6, rain=True, pan=(0.25, 1.0), screen=dict(cx=520, cy=170, size=38, maxw=480), bub=dict(cx=440, cy=95, text="Dante! Tulungan mo ako... nawala 'yung buong video ko!", tail=(640, 205), maxw=330, size=30), at=0.3),
    dict(p=2, dur=2.6, rain=False, bub=dict(cx=190, cy=105, text="Kailan deadline?", tail=(400, 440), maxw=220, size=32), at=0.25),
    dict(p=3, dur=2.9, rain=True, bub=dict(cx=600, cy=105, text="...Bukas ng umaga.", tail=(400, 300), maxw=240, size=32), at=0.4),
    dict(p=4, dur=3.9, rain=True, pan=(0.75, 0.15), screen=dict(cx=560, cy=150, size=38, maxw=460), bub=dict(cx=600, cy=90, text="Upo ka. Gagawa tayo ng bago.", tail=(260, 230), maxw=300, size=30), at=1.2, sfx=0.2),
    dict(p=5, dur=4.8, rain=False, bub=dict(cx=330, cy=150, text="Walang imposible... basta may AI.", tail=(190, 280), maxw=280, size=27, whisper=True), at=0.8),
]
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    t = json.load(open(sys.argv[1]))
    for s, tt in zip(SHOTS, t):
        s["dur"], s["at"] = tt["dur"], tt["at"]

END = 1.6
random.seed(3)
drops = [(random.uniform(0, W), random.uniform(0, H), random.uniform(28, 60)) for _ in range(140)]
title_font = ImageFont.truetype(SFX_FONT, 150)
small_font = ImageFont.truetype(FONT, 40)

def ease(x):
    return 1 - (1 - min(max(x, 0), 1)) ** 3

def bubble_layer(panel, spec):
    lay = Image.new("RGBA", panel.size, (0, 0, 0, 0))
    bubble(lay, **spec)
    return lay

def sfx_layer(panel):
    lay = Image.new("RGBA", panel.size, (0, 0, 0, 0))
    sfx(lay, 300, 400, "TAK TAK TAK!", size=96)
    return lay

def background(panel):
    bg = panel.resize((W, round(W * panel.height / panel.width) * 3))
    bg = bg.resize((W, H)).filter(ImageFilter.GaussianBlur(40))
    return ImageEnhance.Brightness(bg).enhance(0.45)

idx = 0
def emit(img):
    global idx
    img.save(f"{OUT}/f{idx:05d}.jpg", quality=90)
    idx += 1

for si, s in enumerate(SHOTS):
    panel = P[s["p"]]
    bg = background(panel)
    blay = bubble_layer(panel, s["bub"])
    slay = sfx_layer(panel) if "sfx" in s else None
    n = round(s["dur"] * FPS)
    for k in range(n):
        t = k / FPS
        prog = k / max(n - 1, 1)
        pan = panel.copy().convert("RGBA")
        # sfx + shake
        dx = dy = 0
        if slay is not None and t >= s["sfx"]:
            a = ease((t - s["sfx"]) / 0.15)
            tmp = slay.copy(); tmp.putalpha(tmp.getchannel("A").point(lambda v: int(v * a)))
            pan.alpha_composite(tmp)
            if t - s["sfx"] < 0.9:
                dx, dy = random.randint(-9, 9), random.randint(-9, 9)
        # bubble pop
        if t >= s["at"] and "screen" not in s:
            a = ease((t - s["at"]) / 0.18)
            sc = 0.8 + 0.2 * a
            b = blay.resize((round(blay.width * sc), round(blay.height * sc)), Image.LANCZOS)
            cx, cy = s["bub"]["cx"], s["bub"]["cy"]
            ox, oy = round(cx - cx * sc), round(cy - cy * sc)
            b.putalpha(b.getchannel("A").point(lambda v: int(v * a)))
            tmp = Image.new("RGBA", pan.size, (0, 0, 0, 0)); tmp.paste(b, (ox, oy))
            pan.alpha_composite(tmp)
        # camera: wide panels fill the height and pan; others push in
        if "pan" in s:
            ph = 1250
            pw_full = round(ph * panel.width / panel.height)
            z = 1.0 + 0.04 * ease(prog)
            pim = pan.convert("RGB").resize((round(pw_full * z), round(ph * z)), Image.LANCZOS)
            cw, ch = 1000, ph
            a0, a1 = s["pan"]
            f = a0 + (a1 - a0) * (0.5 - 0.5 * math.cos(math.pi * prog))
            x0 = round((pim.width - cw) * f)
            y0 = (pim.height - ch) // 2
            pim = pim.crop((x0, y0, x0 + cw, y0 + ch))
            if t >= s["at"]:
                k_ = (ph * z) / panel.height
                tx = s["bub"]["tail"][0] * k_ - x0
                ty = s["bub"]["tail"][1] * k_ - y0
                tx, ty = min(max(tx, 40), cw - 40), min(max(ty, 40), ch - 40)
                sp = s["screen"]
                lay = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
                bubble(lay, sp["cx"], sp["cy"], s["bub"]["text"], tail=(tx, ty), size=sp["size"], maxw=sp["maxw"])
                a = ease((t - s["at"]) / 0.18)
                sc = 0.8 + 0.2 * a
                lb = lay.resize((round(cw * sc), round(ch * sc)), Image.LANCZOS)
                lb.putalpha(lb.getchannel("A").point(lambda v: int(v * a)))
                tmp = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
                tmp.paste(lb, (round(sp["cx"] - sp["cx"] * sc), round(sp["cy"] - sp["cy"] * sc)))
                pim = pim.convert("RGBA"); pim.alpha_composite(tmp); pim = pim.convert("RGB")
        else:
            z = 1.0 + 0.07 * ease(prog)
            pw = 1000
            ph = round(pw * panel.height / panel.width)
            pim = pan.convert("RGB").resize((round(pw * z), round(ph * z)), Image.LANCZOS)
            cw, ch = min(pim.width, pw), min(pim.height, ph)
            pim = pim.crop(((pim.width - cw) // 2, (pim.height - ch) // 2,
                            (pim.width - cw) // 2 + cw, (pim.height - ch) // 2 + ch))
        frame = bg.copy()
        px, py = (W - cw) // 2 + dx, (H - ch) // 2 - 60 + dy
        d = ImageDraw.Draw(frame)
        d.rectangle((px - 8, py - 8, px + cw + 7, py + ch + 7), fill="white")
        frame.paste(pim, (px, py))
        # rain over the whole frame on night shots
        if s["rain"]:
            d = ImageDraw.Draw(frame)
            for (x, y0, ln) in drops:
                yy = (y0 + k * 55) % (H + 80) - 80
                d.line((x, yy, x - 6, yy + ln), fill=(190, 205, 230), width=2)
        # slide-in at the start of each shot
        if k < 6 and si > 0:
            a = ease(k / 6)
            frame = Image.blend(Image.new("RGB", (W, H), "white"), frame, a)
        emit(frame)

# end card
last = Image.open(f"{OUT}/f{idx-1:05d}.jpg")
for k in range(round(END * FPS)):
    a = ease(k / 12)
    fr = Image.blend(last, Image.new("RGB", (W, H), (12, 10, 14)), 0.75 * a)
    d = ImageDraw.Draw(fr)
    tw = d.textlength("DEADLINE", font=title_font)
    d.text(((W - tw) / 2, H / 2 - 120), "DEADLINE", font=title_font, fill=(255, 214, 64),
           stroke_width=6, stroke_fill="black")
    st = "CHAVZ  x  Adam Solution"
    d.text(((W - d.textlength(st, font=small_font)) / 2, H / 2 + 70), st, font=small_font, fill="white")
    emit(fr)

out = "motion_manga.mp4"
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{OUT}/f%05d.jpg"]
if len(sys.argv) > 2 and os.path.exists(sys.argv[2]):
    cmd += ["-i", sys.argv[2], "-c:a", "aac", "-b:a", "192k", "-shortest"]
cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out]
subprocess.run(cmd, check=True)
print("frames", idx, "sec", idx / FPS)
