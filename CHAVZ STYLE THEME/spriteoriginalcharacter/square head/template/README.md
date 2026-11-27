# chavzsquare template (from chavzloop-002 v2, approved look 2026-11-11)

Copy this folder to `F:\dante\CLAUDE\chavzloop\NNN-chavzsquare\film\` and follow `..\STYLE.md` §10.

| File | What it is | Change per video? |
|---|---|---|
| `index.html` | page + all CSS (captions with red border, chapter pills, toast, windows) | rarely |
| `ui.js` | the screens (Claude, Explorer, 3rd window, taskbar) — `data-a` keys for every touch point | **yes** — redraw for the topic; keep the Claude geometry + preview |
| `film.js` | timeline: captions `LN`, camera, sprite moves, cursor, typing, square-head window `T.sq0/T.sq1`, loop ending | **yes** — re-hang every beat on the new words |
| `main.js` | draws the sprite `chavz(c, q)` incl. the square head, props, HUD | no |
| `chavz.js` | lip-sync visemes from word timings | no |
| `chavz/` | sprite images (small set) + mouth swaps | no |
| `mix.py` | score + foley + voice levelling | set the `drop` / `back` moments via events in film.js |
| `build.sh` | full build → `chavzloop-NNN.mp4` + `-HQ.mp4` | set `NAME`, poster time |
| `tools/subs.mjs` | `.srt` from the captions | set `DUR`, first cue text |
| `tools/fbmaster.sh` | HQ master for Facebook | no |
| `fonts/` | Inter, Newsreader, JetBrains Mono (OFL) | no |

Not included (made per video): `voice/voice.wav` + `voice/words.json`, `frame0.jpg` (render it first), `out/`.
