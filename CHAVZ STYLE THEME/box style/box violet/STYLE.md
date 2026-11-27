# BOX VIOLET — our own style (Teng, 2026-11-12)

Short name for video names: **`boxviolet`** (e.g. `chavzloop-009-boxviolet`). 16:9 by default (9:16 possible).
Look: `look.jpg`. Reference film: `F:\dante\CLAUDE\chavzloop\trial-boxviolet-mahal\` (Mahal trial,
`mahal-boxviolet-brand-HQ.mp4`). Built from the Lemo-Opuscar "Constructivist Montage" style (MIT) and made ours:
**our brand colours, our sprite, our captions, our loop.** We never call it by the old name.

**Sister style: box pink** (`../box pink/`, Teng approved 2026-11-12) — same engine in pink / black / white / lime,
v8 lip-sync and bold black outline; use it for calm Taglish essays over archive footage. See `../box pink/STYLE.md`.

## What it is
Real archive footage and photos, printed as one black-and-white poster, cut on the beat. Big diagonal **violet
bands** carry the words; **boxes** (windows) hold the film; numbers count; a document gets a violet marker; two
ideas crash together to make a third. Teng's real sprite is the only living colour, cut out with a white border.

## Brand (always) — see `I:\SPRITEBRAIN\brand\BRAND-STYLE.md`
- **light violet `#9A8BF2`** = every band, block, wipe, marker, frame, counter, square-head border.
- **white `#FFFFFF`** / **black `#111111`** = grounds and text. Footage printed black → white (no warm tint).
- **yellow/gold `#FFD23F`** = only (1) the gold border on the **big hero words** of a scene (thin gap + thin gold
  line, like the square head; black word → white gap, white word → black gap) and (2) the caption word chip.
- Captions: see-through violet pill, white Poppins ExtraBold lower case, spoken word on a yellow chip, black text.

## The moves (pick per film, not all)
| Move | How |
|---|---|
| Title on a band | violet band at −18° across the frame, words on its centre line, a box of footage above it |
| A + B → idea | band A slams from the left, band B from the right, they cross; the key word turns into a violet block |
| Box of footage | slanted rectangle (`slant()` / `rectRot()`), framed, footage cover-fitted, small source tag |
| Split strips | the frame turned to the axis, 3 strips × 2 boxes, one box changes per beat |
| Marked document | a note/page slams in tilted; a violet marker crosses the exact words as they are said |
| Iris | a violet circle drawn on a photo opens into it |
| Grid | 3×3 boxes light up per half-beat in a spiral; the centre is a violet block |
| Hard-cut stamps | one word per cut, grounds alternating white / black / violet |
| Acceleration + counter | full-frame tilted boxes, cuts halving, a counter in a violet block jumps per cut; music stops, only machines |
| Tower | strips stack floor by floor, the camera climbs, a counter runs; Chavz rides the top (square head here) |
| Silence → hit | half a beat of black with one violet dot, then the biggest hit |
| Loop back | violet wipe into frame 0's exact picture on the script's last word |

## Chavz
Real sprite, full colour, white cut-out border (`bordered()`), blink + lip-sync from the voice's word timings,
hops with squash, poses per beat. Square-head section on the beat (border violet). Keep him and all big type out
of the caption strip at the bottom.

## Sound
Sampled orchestra (VSCO 2 CE + VCSL, CC0 — `sh tools/fetch.sh instruments vsco2ce` / `vcsl` in the Lemo library):
spiccato cellos + staccato bassoon ostinato, strings bed, horn/trumpet stabs, xylophone per counted cell/floor,
trombone chords up the tower, timpani roll into the silence, tutti + gong on the hit. The film is a whole number of
bars; every tail past the end wraps to the start (the score loops). Foley: slams, stamps, marker scrubs, paper,
clanks. Voice phrase-levelled, seam word matched. −14 LUFS.

## Build (copy `template\` to `F:\dante\CLAUDE\chavzloop\NNN-boxviolet\film\`)
1. Footage: `tools/footage.py` / `tools/cq.py` (Commons, Internet Archive; licence must be PD / CC0 / CC BY) →
   `raw/`; set `CLIPS`/`PHOTOS` in `tools/prepm.py` → `python tools/prepm.py all` → `assets/`.
2. Voice: `voice/voice.wav` (48 kHz) + `voice/words.json`. **The last word must flow into the first** (cut the take
   so the seam doesn't repeat a word).
3. `index.html`: set `DUR` (whole bars), `T` (scene starts on the words), scenes S1…S12, `SUBS`/captions, `EV`.
4. **Screenshots first** (`node core/render/still.mjs <film> <times> --out <dir>` + `sheet.py`) → Teng → fix →
   repeat. **Render only on Teng's OK.**
5. Render: `events.mjs` → `mix.py` (LIB set) → `video.mjs --fps 30` → `mux.sh … 30 0` (grain 0: grain breaks the
   loop) → `FBEXTRA="-force_key_frames 0,<DUR-0.1>" sh tools/fbmaster.sh …` → `loopcheck.py` PASS.

## Lessons (Mahal trial)
- Grain in the mux broke the loop check (1.6) — keep grain 0; the paper fibre gives texture.
- The last frame is a P-frame: force a keyframe near the end or the loop check lands ~1.01.
- Text and Chavz must stay out of the caption strip (y > ~930 in 16:9).
- Gold border on every word was too much — only the hero words.
- Violet on white reads softer than red did; keep violet words big.
