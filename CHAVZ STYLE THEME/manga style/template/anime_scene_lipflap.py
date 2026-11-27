"""Silent lip-flap preview: composites mouth/eye patches onto the rest frame.
Timing is estimated from the script (no audio yet); the final version
drives the mouths from the real voice tracks instead."""
import random, subprocess, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 720, 1280
FPS = 24
SRC = os.getcwd()  # folder with rest.jpg, rest2.jpg, dante_open.jpg, ...
OUT = os.path.join(os.getcwd(), "frames")
os.makedirs(OUT, exist_ok=True)

rest_cam = Image.open(f"{SRC}/rest.jpg").convert("RGB")      # Dante looking at camera
rest = Image.open(f"{SRC}/rest2.jpg").convert("RGB")         # Dante looking at Mika
dante2_open = Image.open(f"{SRC}/dante2_open.jpg").convert("RGB")
dante2_blink = Image.open(f"{SRC}/dante2_blink.jpg").convert("RGB")
dante_open = Image.open(f"{SRC}/dante_open.jpg").convert("RGB")
mika_half = Image.open(f"{SRC}/base_clean.jpg").convert("RGB")  # open smile
mika_open = Image.open(f"{SRC}/mika_open.jpg").convert("RGB")
blink = Image.open(f"{SRC}/blink.jpg").convert("RGB")

def mask(box, blur=3):
    m = Image.new("L", rest.size, 0)
    ImageDraw.Draw(m).ellipse(box, fill=255)
    return m.filter(ImageFilter.GaussianBlur(blur))

# regions in 452x800 source coordinates
M_DANTE_MOUTH = mask((80, 307, 119, 333))
M_MIKA_MOUTH = mask((322, 332, 355, 359))
M_DANTE_EYES = mask((60, 280, 125, 305))
M_MIKA_EYES = mask((318, 311, 364, 334))
M_D2_MOUTH = mask((96, 306, 124, 330))
M_D2_EYES = mask((86, 280, 114, 302))

# (speaker, line, seconds)
SCRIPT = [
    ("M", "Uy Dante, paano mo na-edit 'yung video mo? Ang ganda, parang pang-pro!", 3.8),
    ("D", "Secret lang 'to ha... AI lang katulong ko.", 2.8),
    ("M", "AI? As in lahat?", 1.6),
    ("D", "Hindi lahat. Ako sa script, boses ko pa rin.", 2.8),
    ("D", "AI sa drawings, tapos code ang nagpapagalaw.", 2.8),
    ("M", "Weh? Eh paano 'yung bibig nila, sabay sa salita?", 3.0),
    ("D", "Binabasa ng code 'yung boses, tapos pinapalitan 'yung bibig every frame.", 3.8),
    ("M", "Grabe! Pwede bang lagyan ng pusa?", 2.2),
    ("D", "...Ayan, may pusa na.", 1.8),
    ("D", "Gusto mo rin ng ganito? Message mo lang ako.", 2.8),
]
GAP = 0.35

font = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "komika.ttf"), 30)
random.seed(7)

def wrap(text, width=26):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines

# build per-frame timeline
timeline = []  # (speaker, mouth_state, line)
for spk, line, dur in SCRIPT:
    n = int(dur * FPS)
    i = 0
    while i < n:
        hold = random.choice([2, 2, 3, 3, 4])
        state = random.choice(["open", "half", "open", "closed"]) if i < n - 3 else "closed"
        for _ in range(hold):
            if i < n:
                timeline.append((spk, state, line)); i += 1
    for _ in range(int(GAP * FPS)):
        timeline.append((None, "closed", None))

total = len(timeline)
blink_frames = set()
f = 30
while f < total:
    for k in range(3):
        blink_frames.add(f + k)
    f += random.randint(60, 110)

for idx, (spk, state, line) in enumerate(timeline):
    to_cam = line is not None and line.startswith("Gusto mo")
    fr = (rest_cam if to_cam else rest).copy()
    if spk == "D" and state != "closed":
        if to_cam: fr.paste(dante_open, (0, 0), M_DANTE_MOUTH)
        else: fr.paste(dante2_open, (0, 0), M_D2_MOUTH)
    if spk == "M" and state != "closed":
        fr.paste(mika_open if state == "open" else mika_half, (0, 0), M_MIKA_MOUTH)
    if idx in blink_frames:
        if to_cam: fr.paste(blink, (0, 0), M_DANTE_EYES)
        else: fr.paste(dante2_blink, (0, 0), M_D2_EYES)
        fr.paste(blink, (0, 0), M_MIKA_EYES)
    # slow push-in
    t = idx / total
    z = 1.0 + 0.04 * t
    cw, ch = rest.width / z, rest.height / z
    x0, y0 = (rest.width - cw) / 2, (rest.height - ch) * 0.45
    fr = fr.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.LANCZOS)
    if line:
        d = ImageDraw.Draw(fr)
        lines = wrap(line)
        y = H - 260 - 44 * (len(lines) - 1)
        for ln in lines:
            tw = d.textlength(ln, font=font)
            d.text(((W - tw) / 2, y), ln, font=font, fill="white",
                   stroke_width=4, stroke_fill="black")
            y += 44
    fr.save(f"{OUT}/f{idx:05d}.jpg", quality=92)

subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
                "-i", f"{OUT}/f%05d.jpg", "-c:v", "libx264", "-preset", "veryfast",
                "-crf", "20", "-pix_fmt", "yuv420p",
                "anime_scene_lipflap.mp4"], check=True)
print("frames", total, "seconds", total / FPS)
