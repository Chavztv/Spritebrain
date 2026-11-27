# Sprite Chavz (the presenter) — Teng's real character, never pixelated

Teng's rule (2026-11-11): **use the approved sprite character itself. Do not turn it into pixel art or any other "mascot" version.** It *replaces* a style's mascot.

## The kits
- Default (black jacket, approved 2026-11-07): `F:\dante\CLAUDE\herk-edit-kit\video-projects\_chavz-kit-higgsfield\character\` — `base.png`, `blink.png` (840×1440, opaque white), `swaps\{closed,small,open,wide,round}.png` (840×840 RGBA, pasted at (0,130)).
- Outfits (approved, ⚠️ real trademarks — flag for monetized posts): `_chavz-kit-higgsfield-ny-knicks`, `-la-dodgers`, `-varsity-mm`.
- **Poses made for chavzloop 001** (Magnific Nano Banana 2.1, 65 credits each, approved head pasted back): `F:\dante\CLAUDE\chavzloop\poses\kits\{point,cheer,shh,thumbs}\character\` — base + blink + the approved head-clipped swaps. `shh` has no lip-sync (finger on the lips). Raw generations in `poses\raw\`.

## Making a new pose (only if the user asks for one; ~65 credits)
1. Upload `poses\master-on-white.jpg` (or reuse its creation) as an `image` reference; `images_generate` with `mode: imagen-nano-banana-2-1`, `aspectRatio 9:16`, `resolution 2k`, `count 1`. Prompt: keep everything identical (same face, glasses, outfit, size, position, framing, plain pure white background), change ONLY the arms/hands, "do not move or resize the head". `simulate_cost` first.
2. `F:\dante\CLAUDE\CHAVZ_PHASE1B\venv\Scripts\python.exe -I <skill>\scripts\build_pose_kit.py <pose.png> <kit folder> [--keep-lower-face]` — aligns the pose to the master on the face (001: error ~6/255), pastes the approved head (keeping hands that cross it), writes base/blink/swaps in the approved frame.
3. Check sheet: base / base+open swap / blink for every pose, read it.

## Placing him (approved chavz-showcase 9:16 values)
| place | s | cx, cy | clip | caption y |
|---|---|---|---|---|
| hook | 1.0 | 540, 1060 | inset(590px 0 0 0) | 1500 |
| split | 0.85 | 540, 1300 | inset(900px 0 0 0) | 1560 |
| bubble | 0.45 | 538, 1410 | circle(190px at 540px 1375px) | 1560 |
| pop | 0.95, rot −7 | 860, 1320 | inset(900px 0 0 0) | 1560 |
| call | 0.5 | 820, 1040 | inset(850px 90px 690px 650px round 24px) | 1420 |
| giant | 1.55 | 540, 1330 | inset(790px 0 0 0) | 1560 |

The sprite has a white background: it sits in a `.cbox` (cream radial gradient) clipped to the placement, and the image layer uses `mix-blend-mode: multiply` — so it only works over a light background. The world camera centres on the screen area **above** the presenter (`yc` in 001's `presenter.js` / `main.js`).

## In a Lemo film (001 is the template)
`film\presenter.js` (placements + pose schedule + blink + lip-sync from `viseme()` in `chavz.js`), `film\chavz\` (the images), presenter drawn in `main.js` `presenter()`. Pose map used in 001: steps → point · secret → shh (giant) · "66" → cheer (pop) · link → bubble · Claude working → call · ✓ checks → cheer · loop → thumbs · final push → he slides out so the preview of frame 0 fills the screen (the loop still matches).

## ✅ What Teng approved for chavzloop (2026-11-11) — use this by default
**Replace the style's mascot one-to-one with the small sprite**: same moves, same spots, same size as the mascot. NOT the big presenter placements above (those are for chavz-showcase; Teng chose the v1 look).
- Images: `film\chavz\<pose>\{base,blink}_s.png` (420×720, white background cut to transparent — shirt and sneakers kept) and `film\chavz\swaps\<mouth>_s.png` (420×420 at 130/1440 of the height).
- Size: **140 world px wide** (= the old pixel mascot's width), i.e. 240 px tall at camera zoom 1; feet at 1416/1440 of the frame height, body centre at x 387/840.
- Pose from the mascot action: jump / arms up → `cheer`; wave / point → `point`; finger-to-lips → `shh`; otherwise `default`. Blink image on blink; lip-sync swap from `viseme()` (not during `shh`). Squash-and-stretch = scale on the sprite box (origin at the feet), flip for direction, a 1.5% bob while walking, landing dust and the soft shadow stay.
- Code: `001-claude-loop-reels\film\main.js` → `chavz(c)`.
- **No idle bob** (Teng, 2026-11-11): he stands still between moves — only jumps, walks and landings move him.
- **The last jump = "back into his body"**: he jumps from his last spot into the render preview, shrinking to exactly the size of his own small body in frame 0 (`PX0 = 5 · z0 · PREV.w / 1080`), lands on its exact spot with frame 0's pose and mouth (soft landing squash, no shadow of his own), and **stays** there while the camera pushes in — so the last frame is frame 0. No glow, no fade. Measure the landing spot from the rendered frame 0 (001 needed +3.2 world px on the title anchor and ×0.99 size); verify with `loopcheck.py` (001 v4: 0.52).
