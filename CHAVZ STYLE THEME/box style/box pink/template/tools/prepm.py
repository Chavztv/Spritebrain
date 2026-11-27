#!/usr/bin/env python3
"""raw/ -> assets/ : kino print grade (luminance -> percentile stretch -> S-curve -> ink..paper).
Clips -> 24 fps JPEG sequences (one percentile pair per clip), photos -> graded stills.
    python tools/prepm.py [clips|photos|all] [names...]
"""
import subprocess, shutil, sys, json
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent.parent
RAW, OUT = HERE / "raw", HERE / "assets"
OUT.mkdir(exist_ok=True)
INK = np.array([17, 17, 17], np.float32)
PAPER = np.array([250, 250, 250], np.float32)
FPS = 24


def tone(x, s=0.32):
    return np.clip(x + s * (x - 0.5) * (1 - np.abs(2 * x - 1)) * 2, 0, 1)


def duo(g):
    return (INK + (PAPER - INK) * g[..., None]).astype(np.uint8)


def grade_arr(a, lo=0.8, hi=99.4, s=0.32, p=None):
    if p is None:
        p = np.percentile(a, [lo, hi])
    return tone(np.clip((a - p[0]) / max(1, p[1] - p[0]), 0, 1), s)


# name: (source file, start s, dur s, width px)   — sources are 640x480 16 mm transfers (≤2.5x ceiling)
CLIPS = {
    "fiesta":   ("member", 33.0, 3.0, 1440),    # Manila 1954: bamboo dance at a fiesta
    "lechon":   ("member", 197.0, 3.0, 1440),   # serving rice and lechon outdoors
    "crane":    ("member", 290.0, 2.5, 1200),   # construction crane, work
    "bottling": ("member", 317.0, 2.0, 1200),   # factory machine line
    "bottlewk": ("member", 349.0, 2.5, 1200),   # a worker at the line
    "rondalla": ("member", 498.0, 3.0, 1440),   # rondalla musicians
    "bedside":  ("member", 154.5, 3.0, 1200),   # a man at a woman's bedside (care, patience)
    "basket":   ("member", 49.0, 2.0, 1200),    # boys' basketball
    "cook":     ("dining", 73.0, 2.5, 1200),    # mother and son at the mixing bowl
    "napkin":   ("dining", 105.0, 2.5, 1200),   # mother and son setting the table
    "arrive":   ("dining", 197.0, 3.0, 1440),   # father arrives, greets the family at the door
    "soup":     ("dining", 265.0, 2.5, 1200),   # a boy eating soup
    "table":    ("dining", 505.0, 3.0, 1440),   # family at the dinner table
    "kids":     ("dining", 585.0, 2.5, 1200),   # children at the table
    "rice":     ("opendoor", 109.0, 2.5, 1200), # a plate of rice, a spoon
    "machine":  ("opendoor", 299.0, 2.5, 1200), # a man at a machine
    "factory":  ("opendoor", 329.0, 2.5, 1200), # men on the factory floor
    "tired":    ("opendoor", 1081.0, 2.5, 1200),# a tired father in the kitchen at night
    "line":     ("opendoor", 1333.0, 2.5, 1440),# the factory line, wide
    "worker":   ("opendoor", 1369.0, 2.5, 1200),# a worker at the line
    "hat":      ("opendoor", 757.0, 2.0, 1200), # a man in a hat, travelling
}
PHOTOS = {"jeep1": 2400, "jeep2": 2400, "terraces": 2600, "sinigang": 2400, "skyline": 2600, "tricycle": 2400, "sarisari": 1024}


def clips(only=None):
    mp = OUT / "clips.json"
    meta = json.loads(mp.read_text()) if mp.exists() else {}
    for k, (src, ss, dur, w) in CLIPS.items():
        if only and k not in only: continue
        d = OUT / k
        shutil.rmtree(d, ignore_errors=True); d.mkdir()
        h = round(w * 464 / 624 / 2) * 2
        vf = (f"crop=624:464:8:8,hqdn3d=2:2:4:4,scale={w}:{h}:flags=lanczos,"
              f"unsharp=5:5:0.45:5:5:0,fps={FPS},format=gray")
        subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", str(RAW / f"{src}.mp4"),
                        "-vf", vf, str(d / "%03d.png")], check=True)
        files = sorted(d.glob("*.png"))
        stack = np.concatenate([np.asarray(Image.open(f), np.float32).ravel()[::97] for f in files])
        p = np.percentile(stack, [0.7, 99.5])
        for i, f in enumerate(files):
            a = np.asarray(Image.open(f), np.float32)
            Image.fromarray(duo(grade_arr(a, p=p)), "RGB").save(d / f"{i:03d}.jpg", quality=86)
            f.unlink()
        meta[k] = {"n": len(files), "w": w, "h": h, "src": f"{src}@{ss}"}
        print(k, len(files), "frames", w, "x", h)
    mp.write_text(json.dumps(meta, indent=1))


def photos(only=None):
    for k, w in PHOTOS.items():
        if only and k not in only: continue
        im = Image.open(RAW / f"{k}.jpg").convert("L")
        if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        a = np.asarray(im, np.float32)
        Image.fromarray(duo(grade_arr(a, 0.8, 99.4, 0.3)), "RGB").save(OUT / f"ph_{k}.jpg", quality=90)
        print("photo", k, im.size)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    only = sys.argv[2:] or None
    if what in ("clips", "all"): clips(only)
    if what in ("photos", "all"): photos(only)
