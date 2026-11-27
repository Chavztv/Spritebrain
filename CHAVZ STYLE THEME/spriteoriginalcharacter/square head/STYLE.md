# CHAVZSQUARE — our house style (Teng, approved look of 002 v2, 2026-11-11)

**This is the default look for every `/chavzvideo` loop reel** unless Teng names another style.
Short word: `chavzsquare` · call: `/chavzvideo chavzsquare` (or just `/chavzvideo loop …`).

Base: **Living Screencast** from Lemo-Opuscar (`C:\Users\owner\lemo-opuscar\styles\living-screencast\STYLE.md`) —
a living computer desktop drawn in code, filmed by a camera that whips between windows, with a small character
hopping on the UI. **Plus our Chavz upgrades:** Teng's real sprite (never pixelated), the **square-head section**,
**red lining**, the "back into his body" loop ending, phone-safe framing, low flashing chapter labels.

Reference film: `I:\SPRITEBRAIN\projects\chavzloop-002-screencast\` (v2) — code template in `template\` next to this
file. 001 (`chavzloop-001-screencast`) is the same style without the square head.

---

## 0. The whole recipe in one screen

| Thing | Setting |
|---|---|
| Format | 1080×1920, 30 fps, 9:16 Facebook Reel, ~45–57 s, **loops** (last frame = frame 0) |
| World | one big desktop **3300×1200 px** (Claude window, File Explorer, a 3rd window, taskbar) on a warm peach wall |
| Camera | one take; eases between windows, **whips** (fast, motion-blurred) on chapter changes; zoom **1.6–2.2**, never less than 1.6 (the monitor must fill the frame) |
| Character | **Teng's real sprite**, small: **140 world px wide / 240 tall** at zoom 1; hops on real UI elements; poses cheer / point / shh / thumbs; blink + lip-sync; squash on landing + dust; **no idle bob** |
| Square head | **~10 s in the middle**: body sinks, a **rounded square with a red border** closes on his head (real lip-sync inside), he hops as the square head, then turns back. **Both morphs start on a music beat** |
| Red lining | `#E2382E` — square-head border (≈3.5 % of its size) **and** every caption box (5 px) |
| Captions | frosted card, **Inter 700 44 px**, centred at **y 1290**, accent words in clay `#BD5D3A`, **red 5 px border**, one line of the voice at a time |
| Chapter labels | pill **lower-centre at y 1150**, **Inter 700 40 px**, clay number badge; **flash ~1.6 s then fade** |
| Title (frame 0) | inside Claude's empty state: **Newsreader 46 px**, key word italic clay — the hook line of the script |
| Ending | push into the render preview; his last jump **lands back in his own body** = frame 0 |
| Sound | synthesized band (e-piano, bass, kit) **24 bars exactly over the film**, chiptune blips on jumps/landings, foley (clicks, keys, pops, dings), room tone; **no outro woosh**; voice levelled phrase by phrase; **−14 LUFS** |
| Colour | **no grade** on loops (the warm UI palette is the look) |
| Safe zones | nothing important above y 230 or below y 1498; **text + sprite between x 100 and 980** (phones crop the sides) |
| Files to post | `chavzloop-NNN-HQ.mp4` (~12 Mbps) + `cover.png` + `upload-pack.md` |

---

## 1. Before the edit (what must exist)

1. **Approved script** (`/chavzscript`): English draft → humanizer → Taglish → final check → hook + **loop line**
   (the last line runs into the first, e.g. "…kasi—" → "Bawat reel ko…"). Doable-checked; **test plan run before
   any paid step** (proof saved). Numbers in the voice text as **English words** ("Part two").
2. **Voice**: Chavz voice `xQBcWvYBG6iJ8RZdy3Jj`, `eleven_v4`, one take, `estimate_only` first (~730 credits / 50 s).
3. **Word timings**: `transcribe.py voice.mp3 source --model medium` → `words.json`. **Every beat of the film hangs
   on a word** (`W('word', n)` = start of the n-th occurrence, `WE()` = its end).
4. **Film length** `DUR` = end of the last word + ~0.4 s (002: voice 51.2 s → DUR 51.6). Music grid: `BEAT = DUR / 96`
   (24 bars of 4/4), so the score loops on the bar line like the picture loops on frame 0.

## 2. The screens (ui.js) — redraw real apps, simplified

- **Claude window** `CW = {x:80, y:40, w:820, h:1080}`: sidebar 230 px (New chat, Recents sessions, "Teng" at the
  bottom), main pane. **Empty state** = the title (`.hero`, top 300 in the main pane) + the input box ("How can I help
  you today?", folder chip, clay send button). **Chat state** = tool rows ("✓ Reading …"), cards, task rows, and the
  **render preview** (270×480, shows `frame0.jpg`) at main-pane top 730, chat scrolled up 260 px when it appears.
  ⚠ Keep this geometry: the loop ending's maths depends on it.
- **File Explorer** `EX = {x:1320, y:160, w:880, h:760}`: toolbar (⊕ New ▾ …), address bar, rows (folders = yellow
  icon, `.md` = white doc "MD", `.cmd` = dark doc "▶"). New folder → rename box with caret → typed name.
- **3rd window** `BR = {x:2330, y:150, w:920, h:1000}`: whatever the topic needs (002: the CLAUDE.md editor in Mono,
  rules as red ✗ / green ✓ rows, a change log; 001: the Lemo gallery browser).
- **Small pop-ups** inside windows (002: a dark `sync.cmd` window, "Saved snapshot." in green).
- **Taskbar** across the bottom (y 1144), icons with `data-a` keys; the active app gets a highlight.
- Every element the sprite or cursor touches carries **`data-a="key"`**; positions are **measured live from the
  DOM** each frame (`A(key, fx, fy)`), never hard-coded.
- Palette: ivory `#FAF9F5`, oat `#F0EEE6`, ink `#1F1E1C`, mute `#85827A`, clay `#D97757` / `#BD5D3A`, ok `#2F9E4F`.
  Fonts (OFL): **Inter** (UI, captions), **Newsreader** (title), **JetBrains Mono** (code, files).
- Interfaces are **simplified look-alikes** for a how-to — no logos, no screenshots; credited in `CREDITS`.

## 3. The camera (film.js `cam(t0, d, [x, y, zoom], ease, whip)`)

- Starts at `CAM0 = [605, 560, 1.9]` (the title) — **frame 0 and the end use this exact view**.
- **Eases** (`eio`) for small moves inside a window (0.7–0.8 s); **whips** (`whip` ease, 0.55–0.6 s, motion blur
  and a whoosh) between windows at each new chapter. Typical views: Claude `[605, 560, 1.9]`, Explorer
  `[1600, 560, 1.8]`, 3rd window `[2700, 480–600, 1.6]`, Claude chat `[605, 470, 1.75]`.
- Tiny trackpad drift while holding, **zero at the very start and end** (so the loop frames match).
- **Phone side-crop:** check every shot — the sidebar shot needed `[380, 560, 1.6]` so its text stays past x 100.
- The camera can't show above the monitor top, so **never park the sprite on something near the top**
  (sidebar sessions, the Explorer "New" button) — his head gets cut.

## 4. The sprite (film.js `Actor` + main.js `chavz(c, q)`)

- Images: `chavz/<pose>/{base,blink}_s.png` (420×720 transparent) + mouths `chavz/swaps/{closed,small,open,wide,round}_s.png`
  (placed at 130/1440 of his height). Source: `I:\SPRITEBRAIN\character\small-sprite\`.
- Size: `H = 240·px/5`, `W = H·420/720` (140 wide at px 5). Feet anchor at (387/840, 1416/1440) of the image.
- Moves: `stand(t0,t1,at)`, `walk`, `jump(t0,t1,from,to,height,{big,soft})` — anticipation squash 0.13 s before,
  arc, landing squash 0.22 s + dust puffs; jump/land blips in the score.
- **Where he stands:** on top of a UI element, **to the right of its label** — `at(key, 1, 0, 75)` — never on the text.
  Titles: centre (`at('hero', .5, 0, 0, 2)`).
- Poses from the action: arms up → **cheer**; point/wave → **point**; secret/rule "walang…" → **shh** (`fingerFn`);
  approval → **thumbs**; else default. Eyes: blink every ~2.7 s (deterministic), look l/r/d at what's happening.
- **Lip-sync**: `viseme(words, t)` picks the mouth swap from the word being spoken (videos 001/002). **New videos: use the
  v8 standard** — library talk frames + `tools/taglish_lipsync.py` (see `character/library/README.md`). **No idle bob.**

## 5. The square-head section (Teng's signature)

- **When:** ~10 s in the middle of the film — pick a stretch of 3–5 lines that happen in one or two windows
  (002: from "Tapos may isang file…" 21.5 s to "Pag binuksan…" 31.6 s).
- **On the beat:** `snap(x) = round(x / BEAT) · BEAT`; `T.sq0 = snap(start word − .15)`, `T.sq1 = snap(end word − .55)`.
  Each morph is **0.6 s**; a **ding + pop** on both. `sqAt(t) = ss(seg(t, sq0, sq0+.6)) · (1 − ss(seg(t, sq1, sq1+.6)))`.
- **Morph out (q 0→1):** the body fades in the first 45 % and sinks 35 % of his height; a rounded square forms on his
  head (head square = sprite area x 20, y 15, size 360 of 420×720 = hair to chin), grows to **1.25×** the head and
  slides down to **stand where his feet were**. Morph in = the same backwards.
- **The square:** white frame (padding 7 % of size, radius 22 %), cream inside `rgba(250,236,222)`, soft shadow,
  **red border `#E2382E`, thickness max(2.5 px, 3.5 % of size)**. Inside: his real head with the **same lip-sync
  mouths and blinks**. He still hops, squashes and casts a shadow as the square.
- Test film of the morph alone: `F:\dante\CLAUDE\chavzloop\styles-dev\squarehead-test\` (40 s, loop 0.10).

## 6. Captions, labels, toasts (the HUD, screen space)

- **Captions** (`.cap`): one per voice line (anchored to its first word, ends 0.08 s before the next line),
  fade/slide in 0.12 s; accent words `{like this}` in clay; **red 5 px border**; Inter 700 44 px; y 1290; frosted
  `rgba(250,249,245,.86)` + blur. Line 1 is the on-screen title, so it has no caption. Also exported as `.srt`.
- **Chapter labels** (`.chap`): "01 Sprite Brain"-style pill, lower-centre y 1150, Inter 700 40 px, clay badge;
  **visible ~1.6 s from the chapter start, then fade** (never sits on content).
- **Toast**: "Follow para sa Part N" with a generic blue Facebook "f", top y 400, near the end (on-screen only —
  **never spoken**, no comment bait).
- **Cursor**: black arrow, arcs between targets, clicks with a clay ring; typing shows a caret and per-key clicks.
- Props: pixel ✓ / ✗ marks and little sparks on big moments (rule ticks, "Saved", the loop badge).

## 7. The loop ending

- Last line: the camera **pushes into the render preview** (it shows `frame0.jpg` = the film's own first frame)
  until the preview fills the screen. Push starts ~2.9 s before the end (002: at "pareho" − 0.3 s).
- 0.25 s into the push, Chavz **jumps back into his own body** — the small Chavz on the title inside the preview —
  shrinking to that body's exact size (`PX0 = 5·z0·PREV.w/1080·0.99`), landing on its exact spot (title anchor +3.2),
  same pose and mouth; then stays there (no shadow) to the end. **That last frame = frame 0.**
- **Always render `frame0.jpg` first** (`still.mjs … 0`), or the preview shows a stale image.
- Gate: `loopcheck.py` (first vs last frame mean difference ≤ 1.0 / 255; 002 v2: 0.51).

## 8. Sound (mix.py)

- **Score:** Fmaj7 – Em7 – Dm7 – Cmaj7 (C major) × 6 = **24 bars** over `DUR`; electric piano + round bass + tight
  kit (kick 1 & 3, snare 2 & 4, hats; 8ths from the ✓ section on). **One drop**: pad only, then the band returns
  with a tom fill + crash (002: drop on "Walang pixelated" with a "shh", band back on "HD").
- **Chiptune voice of Chavz:** a square-wave blip on every jump and landing, an arpeggio on each ✓, a rising line
  into the loop. Foley from `core/audio/sfx.py`: clicks, keys, enter, pops, dings, stamps, whooshes on whips.
- **No outro woosh** under the final push (Teng).
- **Voice levelling:** every phrase (split at pauses > 0.25 s) levelled to the opening phrase; the last word matched to
  the first word (cap ×3.2); 40 ms ramps — so the seam "…kasi— / Bawat…" is the same loudness.
- Voice ~10 dB over the music, music ducks under the voice, master compressor, +8 dB into a −3 dBFS limiter,
  `mux.sh` → **−14 LUFS**, peak ≤ −1 dB. Room tone runs the whole film so the seam is silent-proof.

## 9. Build, check, deliver

`sh film/build.sh` does it all: frame0 → events → mix → picture (`video.mjs`, 30 fps, 4 workers) → mux (−14 LUFS)
→ poster + `.srt` → loopcheck → **HQ master** (`tools/fbmaster.sh`: H.264 High, 2-pass ~12 Mbps, TV range, BT.709)
→ loopcheck on the HQ file.

Checks before sending (report them): contact sheet every 3 s (read it: sprite never on text, never cut, nothing in the
phone side-crop, labels not covering content); `ffprobe` 1080×1920 30 fps; `blackdetect` = 0; −14 LUFS; loop PASS on
both files; whisper read-back of the mix; `grep` finds no "lemo lab".

Then: cover (`make_cover.py`, a pose kit cut out, hook text, Chavz Gold), `upload-pack.md`, `upload_report.py add`,
lineup → Done, SPRITEBRAIN log, `sync.cmd`. Posting = `/chavzmanager` on Teng's OK (HQ upload in 9 MB pieces, cover,
AI label ON).

## 10. Making a new chavzsquare video from the template

1. Copy `template\` to `F:\dante\CLAUDE\chavzloop\NNN-chavzsquare\film\`; copy `make_cover.py` next to it.
2. Put the voice in `film\voice\voice.wav` (48 kHz mono) + `words.json`.
3. **ui.js**: redraw the screens this script needs (keep the Claude window geometry + the preview); give every touch
   point a `data-a` key.
4. **film.js** `build()`: set `DUR`; the caption list `LN` (`['firstWord', occurrence, 'Line with {accent}']`); then
   one block per chapter — camera move, sprite jumps/stands/poses, cursor, typing, events — each hung on `W('word')`;
   choose the **square-head window** (`T.sq0`/`T.sq1` on the beat); keep the loop-ending block unchanged.
   `frame(t)` = what each window shows at time t; `hudAt(t)` = chapters (`CH`) + toast.
5. **mix.py**: set the drop/return events (`drop`, `back`) for this script; keep the rest.
6. `build.sh`: set `NAME=chavzloop-NNN`, the poster time; `tools/subs.mjs`: `DUR` and the first cue text.
7. Stills at every chapter (`still.mjs <film> <t>`), fix, then `sh build.sh`, then the checks in §9.

## 11. Lessons learned (don't repeat)

- Digits in the voice text get read in Tagalog ("Part dalawa") → write numbers in English words.
- Sprite on top-of-monitor elements → head cut. Sprite on a label → covers the text. Stand right of labels.
- Chapter pill top-left → covered the sprite. Lower-centre + flash.
- Phones crop the Reel's sides → keep everything between x 100 and 980.
- The mux's ~2 Mbps file looked like 480p on Facebook → always post the HQ master.
- A stale `frame0.jpg` breaks the loop → render frame 0 first.
- The 001 score expected a "count" event; each script needs its own `drop` / `back` events.
