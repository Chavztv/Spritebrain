# Realism Content — making a new line match the mouth

> **STRICT RULE (Teng, 2026-11-27):** before rendering or showing ANY revoiced video, check EVERY line against the
> mouth yourself. Teng must never be the one who finds a sync problem.
> How: run faster-whisper (`word_timestamps=True`) on the ORIGINAL edit audio (`room`) AND on the new voice track
> (`rv_voices.wav`), print both word lists, and compare word by word — not just the first word. Every word must be
> within ~0.1 s. Fix drifting lines (move `at`, change `tempo`, or split a line into more pieces) and check again.
> Only then upload and show.
> Why: whisper marks a line's FIRST word too early (Ang@1.72 when the mouth opens ~2.2), so placing by first word
> alone put "Ang malas naman" ~0.9 s early. Compare the 2nd/3rd words, and the last word for the end.

Problem we had: Starla's "Tulungan mo ako…" was twice as slow as Heidi's mouth, so everything after "Dante!" was late.

## Method (works, checked to ±0.05 s)

1. **Original mouth timing:** word times from `drama-work/transcripts/edit/c<N>.json` (`words: [{w, s, e}]`), mapped
   to the edit timeline: `t = seg_start + (s − seg_in)`. (Episode 1, clip c2 segment: timeline 4.79 = clip 0.125 →
   offset +4.665.) Group the words into phrases (where the speaker breathes).
2. **New line timing:** run faster-whisper with `word_timestamps=True` on the TTS file, and find the quiet points
   between phrases (energy minimum) to cut on.
3. **Place each phrase** at its original phrase start. If a phrase is longer than the mouth, speed it with
   `atempo` (keeps pitch; ≤1.5 still sounds natural, fits panic well). Short fade (12 ms) on each piece.
4. **Check:** run faster-whisper on the new voice track; every word should start within ~0.05–0.1 s of the original.
5. Lines that are one short phrase ("Ano 'yan…?") just start at the mouth's first word.

Episode 1 final placement (timeline seconds):

| Line | Placed at | Notes |
|---|---|---|
| "Dante!" | 7.565 | TTS 0.00–0.66 |
| "Tulungan mo ako…" | 8.685 | TTS 1.00–2.52, atempo 1.5 |
| "nawala 'yung buong video ko!" | 9.64 | TTS 2.54–4.12, atempo 1.12 |
| "…Bukas ng umaga." | 12.767 | trimmed silence |
| "Ano 'yan…?" | 24.228 | |
| "Paano mo… nagawa 'to?" | 32.178 | |

Code: `template/revoice.py` (the `pieces` list does exactly this).
