# Pocket TTS backup voice test (2026-11-24)
Teng's idea: free backup for the YouTube (English) voice if ElevenLabs credits run out.

- Installed: `C:\Users\owner\pocket-tts\.venv` (pocket-tts 4.0.1, Kyutai, CPU, English).
- Voice reference: `ref-chavz-12s.wav` = 12 s of the ElevenLabs Chavz voice (YT-001, 35–47 s).
- Test text: `test-text.txt` (YT-001 opening).
- A = `A-elevenlabs.mp3` (34.7 s, paid) · B = `B-pocket-tts.mp3` (31.6 s, free, made in ~20 s on CPU). Both levelled to -16 LUFS.
- Transcriber check of B: every word read; "I'm Chavz" came out like "On Chuffs" (spell the name phonetically in the text).

Command:
`C:\Users\owner\pocket-tts\.venv\Scripts\pocket-tts.exe generate -q --text "<one line of text>" --voice ref-chavz-12s.wav --output-path out.wav`
(Pass the text as ONE line: with newlines it stopped after the first paragraph.)
Not usable for Taglish reels (English model only).
