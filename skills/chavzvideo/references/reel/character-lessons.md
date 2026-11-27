# Character lessons

These cost real review rounds. Keep them.

- **How it works:** five mouth photos are swapped to the voice, 15 times a second. The lower face is swapped, so the jaw moves.
- **Do not use `mouth-fv`.** The user said it looks like sexual lip biting, and its detector fires on s sounds. `make_talk.py` replaces it with `small`.
- **Sheets fail, single edits work.** A 16-head sheet redraws skin and stubble, so nothing matches. Edit `character/source/head-ref.png` one change at a time, in a new generation each time. Prompts are in `video-projects/chavz-bighead/source/sheets/MOUTH-EDITS.md`.
- **Replacing a mouth:** save the new image over `character/source/mouth-<shape>.png`, run `scripts/build_swaps.py`, and compare it at full size before rendering.
- **Blink:** only the eyelids change, with a one-frame fade. Painting the whole band made the lenses flash and the glasses jump.
- **No blend between mouths.** It made pale, ghosted teeth.
- **New outfit or character:** the whole kit must be rebuilt. That costs about 16.5 Higgsfield credits plus the new image, so ask first.
- **Full-body master (approved 2026-11-07):** `character/chavz-fullbody-master.png`, the Higgsfield 2160x3840 RGBA cutout. Use it for still or non-talking full-body shots and thumbnails. The old swaps do not fit it (jaw ghost, collar seam). Its own talking kit is `video-projects/_chavz-kit-higgsfield`, approved by the user on 2026-11-07 for all new videos: always pass `--kit` with that folder to `make_talk.py` (the script's default is still the old kit), and read its README. Keep mouth edits calm: the first "ee" (a grin) and "oo" (a pucker) were too big and had to be redone. The old `chavz-base-transparent.png` stays as a backup.
- **Licence:** the viseme logic is adapted from talking-explainer (MIT). Keep `LICENSE-talking-explainer.txt` in the kit.
- **Sync comes from the words.** Loudness alone looked wrong to the user. `word_visemes.py` reads the transcript; add new English words to `PRON` so they get the right shapes.

## If the lip sync looks wrong

1. Run `check_lipsync.py` first. Check sound timing before touching any mouth.
2. Ask for the time in the video and what looks wrong, then look at those frames.
3. Wrong shape on one word: add its spoken spelling to `PRON`. Mouth early or late on a word: fix that word's timing. Whole video early or late: fix the audio or video offset. Jumpy: hold shapes longer. Barely moving: adjust the level limits in `word_visemes.py`.
4. Render a new draft, run the gate, and let the user judge it.
5. After one or two failed fixes, stop patching and suggest testing Magnific Speak, with the cost first.
