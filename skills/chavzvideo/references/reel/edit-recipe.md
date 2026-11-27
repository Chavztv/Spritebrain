# Edit recipe

Start from `_chavz-kit/template/build.example.mjs`, the approved 26-second edit. Copy it to the project's `scripts/build.mjs`, and copy `gsap.min.js` to `assets/`. Then rewrite the parts that belong to the topic.

## Change for each video

- `D`: video length.
- `S`: shots. Hook on the speaker, a punch-in, a split layout per point, and a punch-in close.
- `G`: captions as `[wordCount, display, tone]`. Word counts must add up to the transcript, or the script stops.
- `CARDS`: example cards. Each row reveals on its own spoken word.
- Number slots: match the number of points in the script, not always five.

## Keep

- 1080x1920, 30 fps.
- Figure: 840x1440 clip with `mix-blend-mode:multiply` on the warm stage.
- Layouts: `FULL`, `PUNCH` and `SPLIT`, with the face centre at (378,476).
- Captions: 1-3 words in a dark box, on word onsets, off the mouth.
- Video source: `assets/lipsync-sprite.mp4`. Keep root and media timing as in the example.

## Sound

1. Copy `music.example.py` to `scripts/music.py`, then set `D` and the beat so it lands on the second line or first point. It writes `assets/bed.wav`.
2. Use earshot `sfx_list` and `sfx_render` for cues on real moments, with `earshot_sfx.example.py` as a pattern. Let some cuts pass without a sound.
3. Mix voice, bed and effects to `assets/mix-music.wav`: bed about 9-14 dB under the voice and ducked, about -16 LUFS, at or under -1 dBTP.
4. Review with earshot `timeline` and `critique`. These are measurements, not a human listen.

## Render

Run from the project folder:

```powershell
node scripts\build.mjs
npx hyperframes@0.7.109 lint .
npx hyperframes@0.7.109 render . -o renders\ungraded-v1.mp4 --quality standard --quiet
ffmpeg -y -i renders\ungraded-v1.mp4 -vf "scale=in_color_matrix=bt709:out_color_matrix=bt709,format=gbrp,lut3d=../_chavz-kit/grades/chavz-gold.cube,scale=in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -crf 15 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart renders\draft-v1.mp4
```

A 26-second render took under a minute here. The second command adds Chavz Gold and leaves the sound alone. Keep its two `scale` steps, or the colours can shift. All checks run on the graded `draft-vN.mp4`. On reels, Gold turns the dark panels slightly bluer: check that text stays clear.

## Thumbnail

Copy `_chavz-kit/template/showcase/thumbnail-9x16.example.py` to `scripts/thumbnail_9x16.py`, set the values at the top, and run it from the project folder with the Wav2Lip Python. It writes `renders/thumbnail-9x16.png` (1080x1920, Chavz Gold) and `analysis/thumb-9x16-check.png`.

- `HEAD`, `SUB`, `BAND`: the hook, in Taglish, written from the approved script. Keep it short, and never promise more than the video says.
- `CARDS_OK`, `CARDS_Q`: check and question cards. Set both to 0 when the topic has no list.
- `FRAME_T`: a moment in the talking clip with a friendly, open mouth. The whole head must fit, from hair to chin.

Look at the check image: the hook must read at phone size. No brand logos.

## Lessons from the first run

- If the take runs over the limit, copy `scripts/tighten_voice.py` from the skill into the project. It shortens pauses and removes no words. Transcribe the tightened file, and use it for the talking clip and the mix.
- `at('word')` finds the first match. A repeated word needs its count, such as `at('app', 1)`, or the card row appears early.
- Round every scene start to a frame, and give long holds a `holdReason`, as in `build.latest.mjs`.
- `mix.example.py` is the working voice, bed and effects mix. Run it, then `loudnorm` to `assets/mix-music.wav`.
