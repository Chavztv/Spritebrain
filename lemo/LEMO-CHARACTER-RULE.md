# Lemo-Opuscar → our character (STRICT RULE, Teng 2026-11-11)

**In every Lemo-Opuscar style, the style's character is replaced by Teng's sprite self** (`../character/`).
Never pixelate it, never redraw it in the style's look, never invent a new mascot. The style's world, colours,
type, camera, sound and story grammar stay — only the character changes.

## How (proven on chavzloop 001, Living Screencast)

1. **Find the style's character** in its `STYLE.md` / demo (mascot, presenter, puppet, cartoon lead…). Note what it
   does: where it stands, how big it is on screen, its moves (walk, jump, point, react), its expressions.
2. **Replace it one-to-one**: same spots, same moves, **same on-screen size** (001: 140 world px wide = the old
   mascot's width; sprite 240 px tall at zoom 1). Use `../character/small-sprite/` (transparent PNGs) for small
   characters, or `../character/kit-default/` + `../character/poses/` (white background → `mix-blend-mode: multiply`
   over light scenes, or cut to transparent) for big ones.
3. **Map the moves to poses**: jump / arms up → `cheer`; wave / point / "look here" → `point`; secret / quiet →
   `shh`; approval / ending → `thumbs`; everything else → `default`. Need a pose we don't have? Make it (ask first,
   ~65 Magnific credits): `../tools/build_pose_kit.py` — see `../skills/chavzvideo/references/loop/sprite-chavz.md`.
4. **Keep him alive the real way**: blink image every ~3 s, lip-sync mouth swaps from the voice's word timings
   (viseme: vowel → open/round/wide, m/b/p → closed), squash-and-stretch on landings, flip for direction, landing
   dust, soft shadow. **No idle bob** (Teng doesn't want the up-down beat bounce).
5. **Styles with a painted/stylised world** (watercolour, ink, ukiyo-e, pixel RPG, anime…): the world stays in the
   style, the sprite stays real art — that contrast is accepted. Light grading to sit him in the scene (shadow,
   slight colour match) is fine; restyling his face/body is not.
6. **Loop reels**: the last move puts him back exactly where he stands in frame 0 (001: he jumps back into his own
   body inside the render preview), so the loop is seamless. Check with `../tools/loopcheck.py`.

## Code to reuse
- `../CHAVZ STYLE THEME/spriteoriginalcharacter/template/main.js` → `chavz(c)`: draws the sprite from an actor state (pose, blink, mouth,
  squash, flip, size).
- `../CHAVZ STYLE THEME/spriteoriginalcharacter/template/chavz.js` → `viseme(words, t)`: lip-sync mouth from whisper word timings.
- `../CHAVZ STYLE THEME/spriteoriginalcharacter/template/film.js` → `Actor` (stand / walk / jump with anticipation + landing), anchors on
  live DOM elements, the "back into his body" ending.
