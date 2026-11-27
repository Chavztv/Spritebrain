# BOX PINK — approved test (Teng, 2026-11-12)

Short name **`boxpink`** (e.g. `chavzloop-NNN-boxpink`). Folder `CHAVZ STYLE THEME/box style/box pink/` (sister of
`../box violet/`; it was called "Box Violet · Sport" while we tested it).

The box style film engine (same code as box violet) in the **Sport** design. Teng tested it on the Mahal trial and approved it as the look
for **this kind of content**: a calm Taglish essay over archive footage, 16:9, a seamless loop. Use it again
for the same kind of video.

- Reference film: `I:\SPRITEBRAIN\trial-version\Trial HQ\boxpink-HQ-16x9.mp4`
  (preview `mahal-sport-preview-v5.mp4`). Look: `look.jpg`.
- Template: `template/` (a copy of the approved film's code; it opens in Sport by default, `?design=none` = plain).
  Per video, add your own `assets/`, `voice/`, `events.json` and change the scenes in `index.html`.

## The look (Sport design)
- Palette: hot pink `#FF2E88`, black `#0B0B0B`, white `#FFFFFF`, lime `#C6FF00`. Font Barlow italic, weight 800.
- Hero words: a lime **offset shadow** behind the big word.
- **Black outline on every white word**, bold and obvious (`lineWidth = max(5, size × 0.075)`). It's skipped on
  captions and on white words that already sit on black.
- Captions: black box, white upper case Barlow italic, the spoken word turns lime, slight skew.

## Chavz
- **Intro:** a full-screen big Chavz talks until his cue word, then **jumps** small into the film. At the end he
  jumps back to big on the last word, so the **last frame = the first frame** (seamless loop).
- **Lip-sync standard v8** (see `I:\SPRITEBRAIN\character\library\README.md`): `tools/taglish_lipsync.py`,
  letter by letter, `mouth-mid` for every "a", no smile, tongue or scream mouths while talking. Run a solo test
  (`?solo=1`) first.
- **Where Chavz stands (Teng 2026-11-12):**
  1. Empty space in a scene → Chavz goes BIG there.
  2. He always stands ON TOP of the caption, never behind it: feet at or above the caption's top edge (`CAPTOP` in `chavz()`). This includes jumps and the square head.
  3. He never covers words. When text arrives in his space, he jumps once to a free spot on the caption line (`bigToSmall()` in the Ingat film).
- Gestures from the character library on key words (about 0.6 s each).

## Build (same as the Mahal trial)
1. Script → Teng's OK → voice (ElevenLabs; prefer `tools/eleven_tts_timestamps.py` for exact letter times).
2. `taglish_lipsync.py` → `voice/mouth-taglish-v3.json`; `build_talk_frames.py` → `chavz2/`.
3. Screenshots of the whole script first. Teng OKs them.
4. Render: `node core/render/video.mjs <film> --fps 30 --workers 4 --q "design=sport" --out out/video-sport.mp4`.
5. Sound: `mix.py`. Mux: `core/render/mux.sh out/video-sport.mp4 out/mix.wav out/<name>.mp4 30 0` (grain 0).
6. Small 720p preview → Teng's OK → HQ: `FBEXTRA="-force_key_frames 0,55.5" sh tools/fbmaster.sh ...`. A trial's HQ goes to `I:\SPRITEBRAIN\trial-version\Trial HQ\` (rule 11).
7. Loop check: compare frame 0 and the last frame straight from the page (`still.mjs`); they should match exactly
   (0.0). The encoded file shows ~1–1.5/255 of difference, which is only compression.
