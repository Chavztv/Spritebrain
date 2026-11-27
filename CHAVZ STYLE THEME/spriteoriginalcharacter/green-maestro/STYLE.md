# GREEN MAESTRO: our style (Teng, 2026-11-12)

Short name **`greenmaestro`** (e.g. `chavzloop-NNN-greenmaestro`). **9:16** (1080×1920), 30 fps, ~40–55 s loop.
Look: `look.jpg`. Reference trial: `F:\dante\CLAUDE\chavzloop\trial-clone-dashboard\` (preview
`clone-dashboard-preview.mp4`), script `I:\SPRITEBRAIN\trial-version\clone-dashboard\SCRIPT.md`.
Made by cloning the EDIT of a creator "tech tips" reel (talking head + black cards), then making it ours with
Teng's real sprite. Never reuse that creator's words or name.

## What it is
A fast tips/explainer reel that switches between two layers:
1. **Full-screen Chavz** talking: dark room gradient, a green neon line behind him, a quick punch-in on every cut.
2. **Black graphic cards**:
   - a bold white title (Poppins ExtraBold) with **ONE word in green** `#2EE86A`
   - an animated UI mock-up (panel, list, checks, typing)
   - Chavz talking in a **small rounded window** under the card

The two switch with a blur whip. Good for "number one, two, three" lists, how-tos and product/feature demos. Proof
shots (real screenshots) slot straight into a card.

## Look
- **Palette:**
  - black `#050505`
  - white
  - green `#2EE86A` (the accent word, glow on panels, the neon line)
  - grey `#8A8A8A`
  - red `#FF4D4D` for ❌
- **Cards:**
  - the title near the top
  - a mock-up in the middle (panels `#111214` with a thin `#2A2C30` border, or a green glow when it's "ours")
  - Chavz's window at `x 350, y 1170, 380×320` (inside the phone-safe zone)
- **Captions:** one word at a time, centre; on cards at y 1110, plain; on full shots at y 1430 on a dark chip; key words green (regex `KEY` in `index.html`). No caption on frame 0 or on the last cut-off word, so the loop's last frame = frame 0.

## Chavz
- The library talk frames with the **v8 lip-sync** (`tools/taglish_lipsync.py`); a few gestures (`GEST`).
- Full shots: big, standing ON the caption (rule 13). Cards: the small window, like the reel this came from.
- No source labels on screen (rule 14).

## Build (copy `template\` to `F:\dante\CLAUDE\chavzloop\<name>\film\`)
1. Approved script (chavzscript rules; it ends on a cut-off connecting word that joins line 1, e.g. "Kasi—" or "Kaya—", rule 10) → voice (ElevenLabs Chavz) → `voice\voice-full.wav`.
2. `transcribe.py` → `voice\words.json` (fix the spellings to the script) → trim after the last word → `voice\voice.wav`.
3. `taglish_lipsync.py words.json mouth-taglish-v3.json --wav voice.wav`.
4. In `index.html`:
   - set `DUR` (last word end + ~0.12 s) and `BARS`
   - write the cards (`C1…`) and the `SHOTS` list from the word times
   - set the `KEY` words and `GEST`
   - proof pictures go in `assets\`
5. **Render at 9:16:** every `still.mjs` / `video.mjs` call needs `--size 1080x1920`.
6. Sound: `node core/render/events.mjs <film>`, then `mix.py` (Lemo Python: `LIB=C:/Users/owner/lemo-opuscar C:/Users/owner/lemo-opuscar/.venv/Scripts/python.exe mix.py`).
   - set `BEAT = DUR / (bars*4)` and a PROG of that many chords
   - move the hard-coded hit times to the new film's moments
   - check it lands at −14 LUFS (lower with ffmpeg `volume` if needed)
7. Stills → Teng → 720p preview → Teng → HQ (`fbmaster.sh`). A trial's HQ goes to `trial-version\Trial HQ\<style>-<topic>-HQ-9x16.mp4`.
