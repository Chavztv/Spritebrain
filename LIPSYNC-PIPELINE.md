# Chavz lip-sync pipeline: technical breakdown (2026-11-12)

Project: "Mahal" trial film (`F:\dante\CLAUDE\chavzloop\trial-boxviolet-mahal\`).
Problem: Chavz's mouth does not match the Taglish words being spoken.

## 0. Summary

This setup does **not** use a neural lip-sync model: no Wav2Lip, SadTalker, LivePortrait or similar.
- Chavz is a **2D cut-out sprite**: one still photo-style image of the character.
- The talking comes from **swapping between 9 pre-made mouth images**. These are "visemes", fixed mouth shapes.
- A **JSON timeline** says which mouth image to show at each moment.
- The film is drawn frame by frame in an **HTML5 canvas** inside headless Chromium. The frames are screenshotted, encoded with FFmpeg, and the voice audio is muxed on at the end.

The sync quality depends entirely on two things:
1. how accurate the word timestamps are, and
2. how the letters inside each word are turned into mouth shapes and times.

## 1. Software and models

| Step | Tool / model |
|---|---|
| Voice (TTS) | **ElevenLabs** `eleven_v4`, a custom cloned "Chavz" voice. One take, Taglish text. Output WAV, 48 kHz mono. |
| Word timestamps | **faster-whisper** (`medium` model, CPU, int8, `word_timestamps=True`, `vad_filter=True`, `beam_size=5`), run on the generated voice WAV. Script: `I:\SPRITEBRAIN\tools\transcribe.py`. |
| Text → mouth timeline | **Custom Python script** `I:\SPRITEBRAIN\tools\taglish_lipsync.py`. Letter-by-letter rules (see 2). Standard library only. |
| Older method (replaced) | **Rhubarb Lip Sync 1.14.0**. English phonetic recognizer on the raw audio, output `mouth-cues.json`. Rejected: it does not understand Tagalog. |
| Mouth images | Generated on **Higgsfield** (Nano Banana 2.1, image edit) from Teng's photos: 9 mouths + blink eyes. Cut out with the Higgsfield background remover. |
| Face compositing | **Python + Pillow + NumPy**, `I:\SPRITEBRAIN\tools\build_talk_frames.py`. Each mouth image is aligned (±16 px search) to one fixed base face, and only an oval around the mouth/jaw is pasted in with a feathered mask. Output: 18 PNGs (`<mouth>_open.png`, `<mouth>_blink.png`). |
| Animation / drawing | **HTML5 Canvas 2D** in one page (`film/index.html`). `render(t)` draws the frame for time *t*. |
| Rendering | **Node.js + playwright-core (headless Chromium)**: `lemo-opuscar/core/render/video.mjs`. 4 parallel workers each screenshot JPEG frames (quality 95) and pipe them to FFmpeg. |
| Encode / mux | **FFmpeg**, libx264 (`-preset medium -crf 14 -pix_fmt yuv420p`), AAC audio. |
| Not used | Wav2Lip, SadTalker, Blender, MoviePy, After Effects, any phoneme dictionary or G2P model. |

## 2. Lip-sync method

The method is a **timestamp file + text spelling rules**. The raw waveform is not used, and neither is a phoneme dictionary.

1. Whisper gives a word list with times, e.g. `{"word": "Sa", "start": 0.0, "end": 0.22}`.
2. `taglish_lipsync.py` splits each word into letters. Tagalog is spelled close to how it sounds, so each letter becomes a mouth image:

| Letters | Mouth image |
|---|---|
| m b p | `mbp` (lips closed) |
| a | `ah` (open) |
| e | `small` |
| i y s z | `ee` (smile, teeth just showing) |
| o | `oh` |
| u w | `oo` (pucker) |
| f v | `fv` |
| l, th | `l` |
| ng, t d n k g h r c j q x | `small` |

3. The word's time (`start..end`) is divided between its letters. A **vowel counts as 2 units and a consonant as 1**, so the split is even within each vowel/consonant class.
4. Each shape lasts at least **2 frames (66 ms)**; a shorter one is merged into the one before it. Two identical shapes in a row are merged.
5. A silence of **≥ 0.06 s** between words gives the `rest` mouth (closed). A smaller gap holds the last shape.
6. The output is `film/voice/mouth-taglish.json`: `{"mouthCues":[{"start","end","value"}]}`, 282 cues for 55.6 s.
7. During rendering, `mouthAt(t)` binary-searches the cues and picks the image `talk/<value>_<open|blink>.png`. The image swap is instant, with no blending between mouths.

Example output for "Sa Tagalog": `ee 0–0.073`, `ah 0.073–0.22`, then `small/ah/small/ah/l/oh/small` across 0.22–0.94.

## 3. Text and audio processing

- The voice comes from ElevenLabs TTS, given the final Taglish script as text.
- **The script text is not passed directly into the lip-sync step.** The words come from the Whisper transcription of the voice. If Whisper mishears or misspells a Taglish word, the mouth follows the wrong letters.
- The audio is cut after the last word ("Kasi") so the video loops. The trimmed `words.json` keeps the original times; the trim only removed the tail, so the earlier times did not shift.
- The final audio mix (`film/mix.py`) puts music and sound effects under the voice. The voice stays on the same timeline (no time offset was applied to it).

## 4. Frame rate and export

| Item | Value |
|---|---|
| Canvas render | 1920×1080, **30 fps**. Frame *n* is drawn at `t = n / 30`. Each frame is computed from absolute time, with no real-time playback, so frames cannot be dropped. |
| Sprite clip playback inside the page | 24 fps (`CFPS`; only for little clip animations, not for the mouth) |
| Voice WAV | 48 kHz mono, 55.52 s |
| Test video `lipsync-test-solo-v2.mp4` | H.264 30/1 fps, AAC (ffmpeg chose 96 kHz), 55.6 s |
| Merge | The video is rendered first (silent). Then `ffmpeg -i video.mp4 -i voice.wav -c:v copy -c:a aac -shortest`. Both start at t = 0, with no `-itsoffset`. |

## 5. Exact commands

```bash
# 1. word timestamps from the TTS voice
F:/dante/CLAUDE/CHAVZ_PHASE1B/venv/Scripts/python.exe -I I:/SPRITEBRAIN/tools/transcribe.py voice-full.wav out/ --model medium

# 2. letter-by-letter mouth timeline
python I:/SPRITEBRAIN/tools/taglish_lipsync.py film/voice/words.json film/voice/mouth-taglish.json

# 3. mouth images composited onto one base face
python I:/SPRITEBRAIN/tools/build_talk_frames.py I:/SPRITEBRAIN/character/library film/chavz2

# 4. render frames (solo test = only Chavz, plain background)
node C:/Users/owner/lemo-opuscar/core/render/video.mjs film --fps 30 --workers 4 --q "solo=1" --out film/out/video-solo.mp4

# 5. add the voice
ffmpeg -y -i film/out/video-solo.mp4 -i film/voice/voice.wav -c:v copy -c:a aac -shortest lipsync-test-solo-v2.mp4
```

The core of `taglish_lipsync.py` (full file in `I:\SPRITEBRAIN\tools\`):

```python
SHAPE = {**{c:'mbp' for c in 'mbp'}, 'a':'ah', 'e':'small', **{c:'ee' for c in 'iysz'}, 'o':'oh',
         **{c:'oo' for c in 'uw'}, **{c:'fv' for c in 'fv'}, 'l':'l'}
# per word: letters -> (shape, weight 2 vowel / 1 consonant); time split by weight inside [start, end]
# shapes < 2 frames merge into the previous one; gap >= 0.06 s between words -> 'rest'
```

The mouth lookup in the film (`film/index.html`):

```js
const CUES = (await (await fetch('voice/mouth-taglish.json')).json()).mouthCues;
function mouthAt(t) {
  if (t < .06 || t > DUR - .06) return 'rest';
  let lo = 0, hi = CUES.length - 1;
  while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (CUES[mid].start <= t) lo = mid; else hi = mid - 1; }
  const c = CUES[lo]; if (!c || t >= c.end) return 'rest';
  return c.value;   // library mouth name → image talk/<value>_<open|blink>.png
}
```

## 6. Likely causes of the mismatch (our own diagnosis)

1. **Whisper word timestamps are rough** (often off by 100–300 ms) and stretch over pauses. Example: "na" is given 2.00–2.58 s (0.58 s for two letters), so the mouth keeps moving through a silence.
   - Fix: use ElevenLabs' **character-level timestamps** from the `/with-timestamps` TTS endpoint, which come from the same generation, or force-align the known script text (e.g. Montreal Forced Aligner / WhisperX alignment).
2. **Letters inside a word get equal time**, but real speech does not. Stressed vowels are long, and stops like t/k are almost instant.
3. **The transcript, not the script, drives the letters.** Whisper can mishear Taglish words.
4. **The mouth images are too extreme.** `ah` is a wide-open scream with both rows of teeth showing, `oo` is a strong pucker, and `l` shows the tongue out. Because "a" is the most common Tagalog letter, the scream face flashes constantly.
5. **The images swap instantly with no lead.** Animators usually show the mouth shape 1–2 frames *before* the sound; we use no offset.
6. **There's no "half-open" shape for fast syllables.** Every "a" gets the full `ah`, even in quick unstressed words like "na", "ang", "sa".
