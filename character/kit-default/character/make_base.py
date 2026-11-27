"""Higgsfield kit: base.png (840x1440, white, same frame as the old kit) and source/head-ref.png from the full-body master.
Placement matches the old base: character top y=18, height ~1398, centred at x=387."""
from pathlib import Path
import json
from PIL import Image
import numpy as np
K = Path(__file__).resolve().parent
M = Image.open(K.parent.parent / '_chavz-kit' / 'character' / 'chavz-fullbody-master.png').convert('RGBA')
a = np.asarray(M.getchannel('A')); ys, xs = np.where(a > 32)
x0, y0, x1, y1 = xs.min(), ys.min(), xs.max(), ys.max()
s = 1398 / (y1 - y0); ox = 387 - s * (x0 + x1) / 2; oy = 18 - s * y0
W, H = 840, 1440
def place(scale_out):  # render the frame at scale_out x 840 width, from the full-res master
    S = s * scale_out; im = M.resize((round(M.width * S), round(M.height * S)), Image.LANCZOS)
    out = Image.new('RGBA', (round(W * scale_out), round(H * scale_out)), (255, 255, 255, 255))
    out.alpha_composite(im, (round(ox * scale_out), round(oy * scale_out))); return out
place(1).save(K / 'base.png')
# head-ref: the same 840x840 window (y 130..970) the swaps use, rendered from the master at ~2.44x -> 2048
big = place(2048 / 840)
big.crop((0, round(130 * 2048 / 840), 2048, round(970 * 2048 / 840))).convert('RGB').save(K / 'source' / 'head-ref.png')
json.dump({'scale': s, 'offset': [ox, oy], 'frame': [W, H], 'swap_y0': 130, 'master': 'character/chavz-fullbody-master.png'}, open(K / 'placement.json', 'w'), indent=1)
print('scale', round(s, 4), 'offset', round(ox, 1), round(oy, 1))
