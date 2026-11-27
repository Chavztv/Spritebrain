# Manga style (`manga`) — Teng 2026-11-26

Colored 1990s anime / manga look with **Teng's anime self (round glasses)** and a second character (Mika).
Three ways to use it, from the same art:

| Mode | What you get | Reference |
|---|---|---|
| **A. Anime scene** | One cozy room, two people talking, mouths + blinks switch with the voice (like the Japanese "cel" editor video) | `reference/anime-scene-lipflap-9x16.mp4` |
| **B. Manga page** | Vertical webtoon page: 5 panels, speech bubbles, SFX | `reference/deadline-manga-page.png` |
| **C. Motion manga reel** | The page brought to life, 9:16: pans, push-ins, bubbles pop in, rain, shake on SFX, real voices | `reference/deadline-motion-manga-9x16.mp4` |

First story made in this style: **"DEADLINE"** (trial, 2026-11-26) — Mika loses her video the night before the
deadline, Dante rebuilds it with AI by sunrise.

> ⚠️ Exception to rule 2 (approved by Teng for this style only): here Teng is drawn as an **anime person**, not the
> sprite. Use `reference/character-dante-anime-glasses.png` as the master reference every time so his face stays the same.

---

## The characters

- **Dante (Teng)** — master ref: `reference/character-dante-anime-glasses.png` (Teng made it; round thin glasses,
  short black hair, light stubble, white tee). Voice: ElevenLabs **Chavz** (`xQBcWvYBG6iJ8RZdy3Jj`), 1 take, `eleven_v4`.
- **Mika** — long brown ponytail with scrunchie, mustard-yellow hoodie, light jeans, white sneakers. Her look lives in
  the scene image `reference/anime-scene/rest2.jpg` (Magnific `xS8pL8ujfW`) — use it as her reference.
  Voice: ElevenLabs **Camille – Warm & Conversational** (`BtcCEANLn920ZIoN9grW`), `eleven_v4`.
- The room: retro editing room, VHS shelves, plants, CRT monitor, desk lamp, big window (sunset / rain / sunrise).

Magnific references (Personal project): Dante master `xS8DKsijfW` · scene with Mika `xS8pL8ujfW`.

## Prompt recipe (Magnific `images_generate`, mode auto, ~135 credits each)

Always pass the references: Dante master + the scene with Mika. Start every prompt with:

> Colored anime manga panel, same warm 1990s hand-drawn cel style, same room and characters as the references.

then the shot (who, pose, emotion, light, weather) and end with **"No text, no speech bubbles."**
(Bubbles/SFX are drawn by our code, never by the AI.) Panel sizes: wide 3:2, close-up 1:1, ending 4:5.
Panel prompts of DEADLINE are in the change log of SPRITEBRAIN.md (2026-11-26) and can be reused as patterns.

---

## Mode A — Anime scene with lip-flap

1. Make the scene (9:16) with both characters, faces visible. Pick one.
2. With `images_retouch` **mode `edit`** (80 credits, quality medium — **never `high`, it costs 270**) make, from the
   same base: talker A mouth open · talker B mouth closed/open · both eyes closed. Write "Change nothing else at all;
   keep … the entire image identical." The edits come back pixel-aligned, so only the mouth/eye patch is pasted.
3. **Characters look at each other, not at the camera** (lesson: Teng said staring at the camera looks weird). Make
   the "looking at camera" version only for the last line to viewers (call to action).
4. If an edit comes back unchanged (it happened with the profile blink), retry once with a stronger wording.
5. `template/anime_scene_lipflap.py` — put the images in a folder (names inside the script), run it there.
   Mask boxes are in 452×800 preview pixels; adjust them if the composition changes.
   For real voice timing, swap the random mouth timeline for `tools/taglish_lipsync.py` output.

## Mode B — Manga page

1. Script: 5 panels, 1 short line each (Taglish), one sound effect, a whisper line at the end.
2. Make the panels (Magnific, ~135 each → ~675 credits for 5).
3. Save as `p1.jpg … p5.jpg` in the video folder, edit the bubble texts/positions in `template/make_page.py`,
   run it there → `manga_page.png`.
   Lettering: **Komika Title** (`template/fonts/komika.ttf`, all caps, real manga look); SFX: **Anton**, yellow with
   black outline; whisper = dashed bubble. Bubble tails stop before the face (never across it).

## Mode C — Motion manga reel (9:16)

1. Voices: one ElevenLabs clip per character with all their lines and `... ...` pauses between lines
   (DEADLINE: 154 + 129 credits ≈ 5¢). Audio tags like `[panicked]`, `[whispering]` work on `eleven_v4`.
2. Find where each line starts/ends: `ffmpeg -i dante.mp3 -af silencedetect=noise=-38dB:d=0.35 -f null -`
3. Fill `soundtrack.json` (copy `template/soundtrack.example.json`): shot lengths, when each bubble pops (`at`),
   which voice cut goes in which shot, rain, keyboard taps → `python make_soundtrack.py soundtrack.json`
   (writes `soundtrack.wav` + `timing.json`; rain and taps are made in code, free).
4. `python motion.py timing.json soundtrack.wav` → `motion_manga.mp4`.
   What it does: wide panels fill the height and **pan** between the speakers, other panels push in; bubbles are
   pinned to the screen with the tail following the speaker; rain on night shots; screen shake on the SFX;
   white flash between shots; end card (title in yellow Anton + "CHAVZ x Adam Solution").
5. No lip-sync in motion manga (bubbles + voice carry it). Lip-sync per panel = 1 mouth edit each (80 credits).
6. Add the signature grade + HQ master at the end like every video.

## Costs (DEADLINE, for planning)

| Step | Credits |
|---|---|
| Character tests (anime, 3D) | 405 Magnific (only once; master now exists) |
| Anime scene ×2 + edits (mouths, blinks, look-at-her) | ~1,180 Magnific |
| 5 manga panels | ~610 Magnific |
| Voices | 283 ElevenLabs (~5¢) |
| Layout, bubbles, animation, rain, taps, sound mix | free (code) |

## Known limits + how we got around them

- The cloud workspace can only see **preview size** Magnific images (452×800 / 1024 px) and cannot download
  ElevenLabs audio. Fix used: open the audio link in the **Claude app's built-in browser on the PC** and save it
  into Downloads (fetch → download in the page), then copy it in. For full-size panels, do the same with the
  Magnific image links, or allow the domains `pikaso.cdnpk.net`, `elevenlabsusercontent.com`,
  `ak-data.magnific.com` in claude.ai Settings → Capabilities.
- For HQ: upscale the chosen panels in Magnific first (check the price), then re-run `motion.py`.

## Files

- `template/` — `manga_draw.py` (fit, wrap, bubble, sfx), `make_page.py`, `motion.py`, `make_soundtrack.py`,
  `anime_scene_lipflap.py`, `soundtrack.example.json`, `timing.example.json`, `fonts/` (komika.ttf, Anton + licence).
  Needs Python with Pillow + numpy, and FFmpeg.
- `reference/` — DEADLINE page + reel, the anime-scene test, the 5 panels + both voice clips, the 8 anime-scene
  layers, Dante's master reference.
- `look.jpg` — what the style looks like.


## MAGI-2 motion manga (2026-11-26)
Real animation of a drawn panel with its own sound (Higgsfield `magi_2`, ~25 credits / 10 s): see **`MAGI-2-MOTION-MANGA.md`** in this folder. Original characters and monsters only.
