"""BiRefNet background removal (free, runs on this PC, no credits).
Cuts the main subject out of a picture and saves a transparent PNG. Works on photos, anime/manga art,
Chavz sprites, products. Much cleaner hair/edges than cutout_white.py, and the background can be anything.

Install once:  double-click tools\\install_birefnet.cmd   (or: py -3.11 -m pip install "rembg[cpu,cli]")
First run downloads the model (~970 MB general, ~220 MB lite) into C:\\Users\\owner\\.rembg\\models — after that it is offline.

Usage:
  python tools/birefnet_cutout.py <image or folder> [out folder] [--model general|lite|portrait|anime|hd] [--mask]
    image  -> <out>/<name>_cut.png        folder -> every jpg/png/webp inside
    --model  general (default, best all-round) · lite (fast) · portrait (people) · anime (drawn art) · hd (big images)
    --mask   also save the black/white mask (<name>_mask.png)
Examples:
  python tools/birefnet_cutout.py character/master/master-on-white.jpg
  python tools/birefnet_cutout.py "CHAVZ STYLE THEME/manga style/reference/panels" out/cuts --model anime
"""
import sys, os, glob

MODELS = {
    "general": "birefnet-general",
    "lite": "birefnet-general-lite",
    "portrait": "birefnet-portrait",
    "anime": "isnet-anime",          # BiRefNet has no anime set; IS-Net anime is the best drawn-art model in rembg
    "hd": "birefnet-hrsod",
}

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__); sys.exit(1)
    model = "general"
    if "--model" in sys.argv:
        model = sys.argv[sys.argv.index("--model") + 1]
        args = [a for a in args if a != model]
    want_mask = "--mask" in sys.argv
    src = args[0]
    out = args[1] if len(args) > 1 else (src if os.path.isdir(src) else os.path.dirname(src) or ".")
    os.makedirs(out, exist_ok=True)

    try:
        from rembg import remove, new_session
        from PIL import Image
    except ImportError:
        print("BiRefNet is not installed yet. Double-click tools\\install_birefnet.cmd first."); sys.exit(1)

    files = sorted(sum([glob.glob(os.path.join(src, e)) for e in ("*.jpg", "*.jpeg", "*.png", "*.webp")], [])) \
        if os.path.isdir(src) else [src]
    files = [f for f in files if not f.endswith(("_cut.png", "_mask.png"))]
    print(f"model {MODELS[model]} - {len(files)} picture(s)")
    session = new_session(MODELS[model])
    for f in files:
        im = Image.open(f).convert("RGB")
        cut = remove(im, session=session)
        name = os.path.splitext(os.path.basename(f))[0]
        cut.save(os.path.join(out, f"{name}_cut.png"))
        if want_mask:
            cut.getchannel("A").save(os.path.join(out, f"{name}_mask.png"))
        print("  done", name)

if __name__ == "__main__":
    main()
