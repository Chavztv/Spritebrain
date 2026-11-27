# Build recipe

Start from `video-projects/_chavz-kit/template/showcase/`, using the format the user chose. For 9:16, copy `build.example.mjs` to the project's `scripts/build.mjs`. For 16:9, copy `build.16x9.example.mjs` to `scripts/build.mjs` and `style.16x9.css` to `scripts/style.css`. Then copy `music.example.py` to `scripts/music.py`, `mix.example.py` to `scripts/mix.py`, the `sfx-*.wav` files to `assets/`, and `_chavz-kit/template/gsap.min.js` to `assets/`.

This look takes ideas from the Lemo-Opuscar Living Screencast guide, but it is built in HyperFrames. Read `~/lemo-opuscar/styles/living-screencast/STYLE.md` when you want more ideas. If the user asks for the full Lemo engine, say it is a separate, bigger build.

## Character placements

Mix placements so the character keeps changing. They all work with the current front-facing kit, with no new images.

These are the 9:16 values. The 16:9 template (1920x1080) has its own `P`, with the character beside the windows instead of below them: `hook`, `splitL`, `bubble`, `bubbleL`, `pop`, `call`, `giant` and `host`. Its captions sit under the windows, and its `S`, `W`, `FIXED` and `BREAK` use word numbers through `T(i)`, so renumber them against the new transcript. Its example content is from claude-connectors-showcase: replace all of it. Its `mix.py` cues use word numbers too.

| Placement | Use it for | Approved values in `P` |
|---|---|---|
| `hook` | Opening question, with a small window above | `s` 1.0 |
| `split` | Explaining a step, window above | `s` 0.85 |
| `bubble` | Tool working on screen | `s` 0.45, circle radius 190 at (540,1375) |
| `pop` | Quick warning or reaction from the edge | `s` 0.95, tilted |
| `call` | Video-call tile inside the app | `s` 0.5 |
| `giant` | The catch or a strong point | `s` 1.55 |
| `host` | Ending | `s` 1.2 |

The user chose the bubble size: the whole head must fit inside the circle. Walking, pointing, sitting or side views need new image edits and mouth images, so ask first.

The clip has a white background and multiplies onto `#cbox`, so the character only works over a light background. `#cbox` sits above the windows and its `clip-path` must leave them visible.

## Change for each video

- `D`: voice length plus about 2 seconds.
- `S`: beats, using `at('word', n)` for cuts. Repeated words need their count. Scene starts are rounded to frames, and long holds need a reason.
- `FIX`, `FIXED`, `TONE`: caption spelling, command captions, ending captions and colours. Check the token numbers against the new transcript.
- `W`: windows, commands and rows. Each row reveals on its own spoken word. Keep tall windows clear of the circle.
- `chart`: replace or remove it to suit the topic.

## Sound

1. In `music.py`, set `D`, the first beat and the fade times. It writes `assets/bed.wav`.
2. In `mix.py`, set `D` and `CUES`. Put effects on real picture moments, and leave some cuts without a sound.
3. Run it, then make the final file:

```powershell
ffmpeg -y -i assets\mix-raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" -c:a pcm_s24le assets\mix-music.wav
```

The first showcase had too many sharp hits, nearly mono sound and a thin low end, so soften some effects and pan them when you can.

## Render

```powershell
node scripts\build.mjs
npx hyperframes@0.7.109 lint .
npx hyperframes@0.7.109 render . -o renders\ungraded-v1.mp4 --quality standard --quiet
ffmpeg -y -i renders\ungraded-v1.mp4 -vf "scale=in_color_matrix=bt709:out_color_matrix=bt709,format=gbrp,lut3d=../_chavz-kit/grades/chavz-gold.cube,scale=in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -crf 15 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart renders\draft-v1.mp4
```

A 64-second render took a few minutes here. The second command adds Chavz Gold and leaves the sound alone. Keep its two `scale` steps, or the colours can shift. All checks run on the graded `draft-vN.mp4`. The grade was tuned on this cream look: check skin and white windows at full size, and see `_chavz-kit/grades/README.md`.

## Thumbnail

For 16:9 videos, copy `_chavz-kit/template/showcase/thumbnail.example.py` to `scripts/thumbnail.py`, set the values at the top, and run it from the project folder with the Wav2Lip Python. It writes `renders/thumbnail.png` (1280x720, Chavz Gold) and `analysis/thumb-check.png`.

- `HEAD`, `SUB`, `BAND`: the hook, in Taglish, written from the approved script. Keep it short, and never promise more than the video says. Keep words like "baka" when the script hedges.
- `CARDS_OK`, `CARDS_Q`: check and question cards. Set both to 0 when the topic has no list.
- `FRAME_T`: a moment in the talking clip with a friendly, open mouth. The whole head must fit, from hair to chin.

Look at the check image: the hook must read at phone size. No brand logos. The user approves the hook with the draft.

For 9:16 videos, do the same with `thumbnail-9x16.example.py`, copied to `scripts/thumbnail_9x16.py`. It has the same values and writes `renders/thumbnail-9x16.png` (1080x1920, Chavz Gold) and `analysis/thumb-9x16-check.png`. It keeps text out of the top 130 px and bottom 320 px, where phone apps put their own buttons, and fits long words to the width on its own.
