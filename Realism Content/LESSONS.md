# Realism Content — lessons (mistakes and fixes)

## Higgsfield /short-drama (`check.py` complaints)
- User's age words must name the character ("Dante is 36"), else leave age null.
- Scene blocking needs entries for everyone; a character not in a scene = `presence: "absent"`.
- `music_quote` must be in the plan when music is chosen.
- Max one clip per started 15 s → merge room clips into one long clip (27 s).
- One action per shot; combine actions into one.
- Protected (no-age) person: some poses are refused ("on her lap" → "held flat in both hands").
- `plan_shown.user_words` must be exactly "Full auto".
- A redo needs the user's words naming the picture → make a new character id instead (e.g. `heidi`).
- Clips need the `take` field set.
- `check.py price` wants the credit number(s) after `--quotes` (e.g. `--quotes 2.69`), not the reply text.
- `check.py sent` wants bare job ids, not JSON.

## Uploads / files
- Copying Teng's photo from another CDN into Higgsfield was refused → always `media_upload_widget` for his photos.
- Sandbox PUT: copy the signed URL exactly (a mangled token gives HTTP 400) and add `-H "If-None-Match: *"`;
  audio uploads are typed `audio/mpeg` → convert to mp3 first.
- The PC shell can't reach the cloudfront CDN (allowlist) → download finished videos with the built-in browser.

## Look
- Characters always staring at the camera looked weird → "Eyelines never at the camera", heads turned to each other.
- A generated girl instead of Heidi → use her real photo (with her OK).

## Voices
- Higgsfield's Tagalog voices sound AI: "Bukas" → "Bagus", "nagawa 'to" mangled. Always replace the voices.
- Voice changer keeps the original delivery → it can't fix pronunciation or unnatural acting; use fresh TTS for that.
- New TTS lines drift from the mouth → split into phrases and place each one (`SYNC.md`).
- Sending full 40 s tracks to the voice changer cost ~1,322 credits; send only the spoken parts.
- Don't start generations in a voice Teng hasn't confirmed (110 credits lost on Heidi Lyn lines).

## Mix
- Cut the old voice out of the room sound inside each line window; fill the night windows with a rain loop taken
  from the silent street shot so gaps don't sound dead.
- Score ~11 dB under the voices (voices −15 LUFS, score −26 LUFS), final −14 LUFS.

## Episode 2 (Isang Payong) lessons
- Tagalog heteronyms: accents / IPA / "bahsa" all failed; dot-split spellings worked (`ba.sah`, `Sa an.ka`) — see VOICES.md.
- Teng caught sync problems 3 times → new STRICT RULE in SYNC.md: word-by-word whisper check of every line before showing.
- A stopped (interrupted) mix can still have changed `cfg.json` — always print the config before the next run.
