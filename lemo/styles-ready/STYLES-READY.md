# Ready-made style templates (all 66 Lemo styles)

Goal (Teng 2026-11-11): every Lemo-Opuscar style is pre-built and polished **once**, with our sprite already in it,
so `/chavzloop <short word>` starts from a finished template instead of from scratch.

## What "ready" means for one style
Folder `lemo/styles-ready/<short>/` containing:
1. `film/` — a 1080×1920, 30 fps template in that style, built from the Lemo demo's techniques:
   - our small sprite as the character (LEMO-CHARACTER-RULE.md): poses, blink, lip-sync, squash/landing, no idle bob;
   - caption design for the style, inside Facebook safe zones;
   - a loop ending that puts the sprite back where frame 0 has him (loopcheck PASS);
   - music/SFX mix with the voice-levelling block, −14 LUFS;
   - clearly marked spots to swap per video: screens/scenes, timeline, captions, words.json.
2. `preview.mp4` — 10–15 s test using the 001 voice (no new cost), for Teng to approve the look.
3. `NOTES.md` — how to fill it for a new video, what to change, what to keep.
Status goes ✅ only after Teng approves the preview.

## How we build them
Batches of about 8, best-fit styles for Chavz content first (B1). Each batch: build → previews → Teng approves/fixes →
sync.cmd + commit. No paid credits needed (code + the existing 001 voice).

## ⭐ House style

`chavzsquare` — ✅ READY (2026-11-11): `../../CHAVZ STYLE THEME/spriteoriginalcharacter/square head/` = full guide `STYLE.md` + `template/` + the square-head test. Default for every loop reel.

## Tracker

| # | Short | Lemo folder | Batch | Status |
|---|---|---|---|---|
| 1 | `screencast` | living-screencast | B1 | ✅ ready (001) |
| 2 | `hologram` | hologram-hud | B1 | ⬜ to do |
| 3 | `keynote` | dark-keynote | B1 | ⬜ to do |
| 4 | `pixel` | pixel-rpg | B1 | ⬜ to do |
| 5 | `chalk` | chalkboard | B1 | ⬜ to do |
| 6 | `whiteboard` | whiteboard | B1 | ⬜ to do |
| 7 | `caption` | caption-news | B1 | ⬜ to do |
| 8 | `dataviz` | dataviz | B1 | ⬜ to do |
| 9 | `crayon` | crayon-book | B1 | ⬜ to do |
| 10 | `anime80s` | cel-anime-80s | — | ⬜ to do |
| 11 | `archive` | archive-lighttable | — | ⬜ to do |
| 12 | `ascii` | ascii-crt | — | ⬜ to do |
| 13 | `backrooms` | backrooms | — | ⬜ to do |
| 14 | `blueprint` | blueprint | — | ⬜ to do |
| 15 | `brick` | brick-toy | — | ⬜ to do |
| 16 | `briefing` | briefing-board | — | ⬜ to do |
| 17 | `circuit` | circuit-board | — | ⬜ to do |
| 18 | `city` | city-symphony | — | ⬜ to do |
| 19 | `countdown` | countdown | — | ⬜ to do |
| 20 | `dataphys` | data-physical | — | ⬜ to do |
| 21 | `deco` | art-deco | — | ⬜ to do |
| 22 | `desktop` | desktop-flythrough | — | ⬜ to do |
| 23 | `engraving` | engraving | — | ⬜ to do |
| 24 | `gameshow` | game-show | — | ⬜ to do |
| 25 | `glass` | stained-glass | — | ⬜ to do |
| 26 | `halftone` | halftone-dossier | — | ⬜ to do |
| 27 | `hd2d` | hd-2d | — | ⬜ to do |
| 28 | `ink` | ink-wash | — | ⬜ to do |
| 29 | `investigate` | visual-investigation | — | ⬜ to do |
| 30 | `iso` | iso-infographic | — | ⬜ to do |
| 31 | `kino` | kino-montage | — | ⬜ to do |
| 32 | `lantern` | paper-lantern | — | ⬜ to do |
| 33 | `lidar` | lidar-survey | — | ⬜ to do |
| 34 | `longtake` | printed-long-take | — | ⬜ to do |
| 35 | `lowpoly` | lowpoly-island | — | ⬜ to do |
| 36 | `memphis` | memphis-diorama | — | ⬜ to do |
| 37 | `microgame` | microgame | — | ⬜ to do |
| 38 | `microscope` | microscope | — | ⬜ to do |
| 39 | `newspkg` | news-package | — | ⬜ to do |
| 40 | `newsreel` | newsreel | — | ⬜ to do |
| 41 | `oil` | impasto | — | ⬜ to do |
| 42 | `oneline` | one-line | — | ⬜ to do |
| 43 | `papercut` | papercut-red | — | ⬜ to do |
| 44 | `pictogram` | pictogram-motion | — | ⬜ to do |
| 45 | `picturebook` | isometric-picture-book | — | ⬜ to do |
| 46 | `popup` | paper-popup | — | ⬜ to do |
| 47 | `product` | glass-product | — | ⬜ to do |
| 48 | `puppet` | shadow-puppet | — | ⬜ to do |
| 49 | `riso` | risograph | — | ⬜ to do |
| 50 | `rubberhose` | rubber-hose | — | ⬜ to do |
| 51 | `satellite` | satellite-briefing | — | ⬜ to do |
| 52 | `scifi` | scifi-toon | — | ⬜ to do |
| 53 | `silent` | silent-film | — | ⬜ to do |
| 54 | `silkscreen` | silkscreen-poster | — | ⬜ to do |
| 55 | `sketch` | urban-sketch | — | ⬜ to do |
| 56 | `spy` | spy-titles | — | ⬜ to do |
| 57 | `swiss` | swiss-motion | — | ⬜ to do |
| 58 | `teardown` | teardown | — | ⬜ to do |
| 59 | `telestrator` | telestrator | — | ⬜ to do |
| 60 | `tiltshift` | tilt-shift | — | ⬜ to do |
| 61 | `toon50s` | midcentury-toon | — | ⬜ to do |
| 62 | `transit` | transit-map | — | ⬜ to do |
| 63 | `ukiyoe` | ukiyoe | — | ⬜ to do |
| 64 | `watercolor` | watercolor | — | ⬜ to do |
| 65 | `whitemodel` | white-model | — | ⬜ to do |
| 66 | `woodcut` | woodcut | — | ⬜ to do |
