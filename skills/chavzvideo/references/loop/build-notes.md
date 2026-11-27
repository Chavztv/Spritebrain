# chavzloop build notes (from video 001 and on)

## Lemo-Opuscar on this Windows PC (fixed once; re-check if the library is re-cloned)

- Library: `C:\Users\owner\lemo-opuscar` (`LIB=/c/Users/owner/lemo-opuscar`). Run its tools from that folder with absolute project paths, e.g. `cd $LIB && node core/render/still.mjs "F:/dante/CLAUDE/chavzloop/NNN-slug/film" 0 --size 1080x1920`.
- **Run `setup.sh` from outside the library folder.** Run from inside it, it mistakes the library for a new clone and fails ("could not create leading directories").
- **Python venv:** the plugin's `setup.sh deps` expects `.venv/bin/python`; uv on Windows makes `.venv\Scripts\python.exe`. Fixed with a shim `.venv/bin/python` (the library's own `tools/directory/library-setup.sh` does the same) and core packages installed with `uv pip install --python .venv/Scripts/python.exe -r requirements.txt`, plus the marker `.venv/.lemo-core`. Use `.venv/bin/python` in `sh` scripts and `.venv/Scripts/python.exe` when a tool rejects the shim (uv does).
- **Demo download (`setup.sh demo <slug>`)** wrote sparse-checkout paths as `C:/Program Files/Git/styles/...` (Git Bash path conversion). Fix: `export MSYS_NO_PATHCONV=1`, read `git sparse-checkout list`, replace `C:/Program Files/Git/` with `/`, and `git sparse-checkout set --no-cone --stdin`.
- Fonts are not in the demo download: run the demo's `tools/fonts.sh` pointed at the film's `fonts/`.
- `core/render/events.mjs` writes `events.json` with lowercase keys `dur` and `ev`.
- `core/audio/sfx.py`: `SR = 48000`; `add(buf, x, at, gain, pan)` on a stereo `(N, 2)` buffer.

## The loop, done right

- The story's last shot pushes into a **render preview showing the film's own frame 0** until the preview fills the frame exactly: final camera `z = 1080 / preview_width`, centred on the preview, and the preview is 9:16.
- Render frame 0 **first** (`still.mjs <film> 0` → copy to `film/frame0.jpg`), then the video. A stale `frame0.jpg` shows the wrong picture in the preview (happened in 001 with a test image).
- At t = 0 nothing may fade in, and nothing may be on screen at the end that isn't in frame 0: no cursor, no caption pill, no chapter pill, no toast; camera drift goes to zero at both ends; the mascot jumps *into* the preview and fades (it is standing in frame 0 inside the preview).
- Line 1 of the script is the **diegetic title** (part of the UI), so frame 0 needs no caption pill.
- Music: make the whole film an exact number of bars (`BEAT = DUR / (bars × 4)`; 001: 24 bars → 100.96 BPM), keep room tone level all the way, so the audio seam is inaudible too.
- Gate: `scripts/loopcheck.py` (001: 0.02 on stills, 0.23 on the MP4 — compression noise).

## Timeline gotchas

- **Repeated words:** anchors like `W('yung')` take the *first* match. Taglish repeats small words ("yung", "at", "kaya", "siya", "step"), so pass the occurrence: `W('yung', 1)`. In 001 the "unang frame = huling frame" box first appeared at 12 s instead of 51 s because of this.
- Captions: `t0 = word − 0.05`, end just before the next line; hold ≥ 1.8 s. Keep the caption pill at y ≈ 1290 (inside the safe zone).
- Vertical view of a desktop: with a 1200-px-tall monitor the camera zoom must stay ≥ 1.6 (view height 1920/z ≤ 1200). Make windows narrow (Claude window 820 px wide) so the important column fits a 9:16 view.
- The mascot must never cover text being read: space chat rows out and **scroll the chat** (a real app behaviour) when a big element (the preview) arrives; hide a chapter pill while the mascot is near it.

## Sound / loudness

- 001's first mux missed: −15.2 LUFS. Cause: the mix was −21.3 LUFS with sharp transients (clicks, thumps, chiptune squares), so loudnorm could not raise it without clipping. Fix in `mix.py`: master compress (thr .18, ratio 3), normalise peaks to 0.7, then **+8 dB into a −3 dBFS limiter** → mux hits −14.0 LUFS, peak −1.5 dB.
- Voice ~10 dB above the music by RMS; duck the music under the voice; Python `hash()` is random per run — don't use it for anything audible.

## Presenter

See [sprite-chavz.md](sprite-chavz.md) (the pixel version was dropped at Teng's request).

## Times (001, for planning)

Download + transcript ~2 min · script ~5 min · voice ~1 min · build ~1–2 h of agent work the first time (much less with the template) · render 1712 frames in ~30 s · mux ~1 min.

## Teng's preferences (from 001 review, final 2026-11-11)

- **Keep the v1 look**: Living Screencast with the small character hopping on the UI, ungraded (no Chavz Gold on chavzloop unless he asks), generic Facebook "f" icon in the follow prompt. He tried a v2 with the big showcase presenter, Chavz Gold and his profile picture, and chose v1 instead.
- **The character is his real sprite Chavz, replacing the mascot one-to-one at the mascot's size** — never pixelated. See sprite-chavz.md, "What Teng approved".
- **No outro "woooosh"** (rising noise sweep) under the final push-in. The mascot's jump/land blips and the soft rising chip line stay.
- **Seamless voice at the loop seam** (Teng, 2026-11-11): ElevenLabs takes often trail off on the last line. `mix.py` levels every phrase (split at pauses > 0.25 s) to the opening phrase's loudness and lifts the last word to match the first word (cap ×3.2), with 40 ms ramps in the pauses. Check the **voice alone** (the mix line "voice only: …"), not the full mix — the band is full under the opening and near-silent under the ending. 001 v5: first/last phrase −19.5/−19.8 dB, "Lahat"/"kasi" −19.3/−20.4 dB. Note whisper's timing for the last word can include the pause before it (001: "kasi" really at 56.5 s, not 56.18).

- **002 (2026-11-11): numbers in the voice text must be English words.** "Part 2 / Part 1" as digits came out "Part dalawa / Part isa"; Teng wants "Part one / Part two". Cost a second take (732 credits). Check the voice text for digits before generating.
- **002 (2026-11-11): the sprite can't stand on anything near the top of the monitor** (Claude sidebar sessions, Explorer "New" button): the camera is clamped to the monitor, so his head is cut off. Stand him on rows lower down, **to the right of the label** (`at(key, 1, 0, 75)`), never on the text itself (he covers it). Keep the HUD chapter pill (screen y 260) off sidebar text.
- **002 v2 (2026-11-11, Teng): phone safe zone + labels + square head.** Facebook on phones crops the LEFT and RIGHT edges of a 1080-wide Reel: keep text and the sprite between screen x ≈ 100 and 980 (the Claude sidebar shot needed cam x 380 at z 1.6). Chapter pills go **lower-centre (screen y ≈ 1150, just above the captions), font 40 px** — never top-left where they cover the sprite. **Square-head section:** in loop reels, ~10 s in the middle where the sprite turns into the square head (body sinks, rounded square closes on the head, real lip-sync + blink inside) and back — both morphs start ON a music beat (`snap(t) = round(t / BEAT) * BEAT`). Code: 002 `film/main.js` `chavz(c, q)` + `film.js` `sqAt(t)`; style test: `F:\dante\CLAUDE\chavzloop\styles-dev\squarehead-test\`.

- **002 v2 (2026-11-11, Teng): red lining.** The square head has a **red border** (`#E2382E`, about 3.5% of the square's size) and **every caption box gets the same red border** (5 px `#E2382E`), so they match.

## 008 lessons (2026-11-19, Teng: "I LOVE THIS EDITING")
- 9:16 kino-montage template: `I:\SPRITEBRAIN\projects\chavzloop-008-kino\film\index.html` (one canvas file, grade() prints any image B/W at load, brand colours, chavz() with square head, captions with script-spelling fixes, events → mix.py).
- Pad the voice ~0.3 s at the start (and shift words.json) so the loop seam "…totoo— / Wala…" has a breath.
- Use our own material as evidence (reel frames, real code text, test stills). Crop old trial frames to avoid their FILM/PHOTO tags (rule 14).
- Chavz back into frame 0: drop down an empty edge, slide in last — never jump across the title.
- `cover()` doesn't clip: wrap it in a clip when the window is smaller than the picture.

## 003 lessons (2026-11-23, hologram HUD, approved)
- 9:16 hologram template: `I:\SPRITEBRAIN\projects\chavzloop-003-hologram\film\index.html` (wireframe `wire()`/`P()` with depth fog + glow, `plate()`, `tbox()` target lock, `leader()`, `rollStr()` rolling titles; violet hue, gold only for locked values) + synth `mix.py` (no samples, half-time in the square head, one drop).
- Slow motion (camera yaw, grid parallax) follows `sin(2πt/DUR)` so frame 0 = last frame for free.
- `build.sh` = small 540×960 preview; `build.sh hq` = HQ. Run the loop check on the full-size render: the shrunk preview reads ~1.1 from compression alone.
- Cover frame: avoid a moment where a title is mid-scramble (rolling glyphs read as garbage on the cover).
