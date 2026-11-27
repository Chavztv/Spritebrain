"""Turn the chavz-bighead sprite faces into one square-pixel grid with a shared palette.
   python pixelate.py <sprite faces dir> <out json> [cols]"""
import json, sys
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
COLS = int(sys.argv[3]) if len(sys.argv) > 3 else 22
names = ['neutral', 'happy', 'wide', 'thinking', 'blink', 'wink', 'focused', 'sparkle',
         'mouth-closed', 'mouth-small', 'mouth-open', 'mouth-wide', 'mouth-round', 'mouth-fv']
imgs = {n: Image.open(f"{src}/{n}.png").convert('RGBA') for n in names}
w, h = imgs['neutral'].size
ROWS = round(COLS * h / w)
small = {n: im.resize((COLS, ROWS), Image.Resampling.BOX) for n, im in imgs.items()}
# one shared palette from all frames (opaque pixels only)
strip = Image.new('RGB', (COLS * len(names), ROWS), (255, 0, 255))
for i, n in enumerate(names):
    rgb = Image.new('RGB', (COLS, ROWS), (255, 0, 255)); rgb.paste(small[n], mask=small[n].split()[3].point(lambda a: 255 if a > 110 else 0))
    strip.paste(rgb, (i * COLS, 0))
pal_img = strip.quantize(colors=16, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
pal = pal_img.getpalette()[:16 * 3]
cols = ['#%02x%02x%02x' % tuple(pal[i * 3:i * 3 + 3]) for i in range(16)]
key = 'abcdefghijklmnop'
frames = {}
for i, n in enumerate(names):
    rows = []
    for y in range(ROWS):
        r = ''
        for x in range(COLS):
            a = small[n].getpixel((x, y))[3]
            idx = pal_img.getpixel((i * COLS + x, y))
            c = cols[idx]
            r += '.' if a <= 110 or c == '#ff00ff' else key[idx]
        rows.append(r)
    frames[n] = rows
palette = {key[i]: c for i, c in enumerate(cols) if c != '#ff00ff'}
json.dump({'cols': COLS, 'rows': ROWS, 'palette': palette, 'frames': frames}, open(out, 'w'), indent=0)
print(f"{COLS}x{ROWS} grid, {len(palette)} colours, {len(frames)} frames")
