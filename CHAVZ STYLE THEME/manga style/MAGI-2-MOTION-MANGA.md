# Motion manga with MAGI-2 (Higgsfield) — added 2026-11-26

A second way to make motion manga, next to the free ffmpeg pan/zoom method in `STYLE.md`: **MAGI-2 animates a
drawn manga panel for real** (characters move, monsters charge, slash flashes, debris), keeps the ink-and-cel look,
and makes its own sound (rain, roars, slash, impact). Approved test: "temple fight" (Teng: "Okay save it").

## Recipe (2 steps)

1. **Keyframe image** — Higgsfield `generate_image`, model `nano_banana_2` (for illustrated/cartoon art), 9:16.
   Prompt shape: `Vertical colored manga / webtoon action panel, clean ink lines with soft cel colors and screentone
   texture, <palette>. <setting>. In the foreground, <hero: look, clothes, action>. Facing him, <monsters>. Dynamic
   diagonal composition, speed lines, flying debris, dramatic tension right before the clash. No text, no speech bubbles.`
   Cost: a few credits.
2. **Animate** — `generate_video`, model **`magi_2`**, `duration` 4–30 (we used 10), `aspect_ratio` 9:16,
   `resolution` 1080p, `generate_audio: true`, medias `[{value: <image job id>, role: "start_image"}]`.
   Write the prompt as **timed beats** (it follows them closely):
   `Animated colored manga action scene, keep the exact drawn ink-and-cel art style of the first frame, ...
   0-2s: ... 2-4s: ... 4-6s: one blinding horizontal slash, a long white light streak across the frame. 6-8s: monsters
   blown back in a burst of white light and debris. 8-10s: hero lands crouched, sheathes the blade with a click.
   Sound: rain, roars, wing flaps, sword draw, slash whoosh, deep impact boom, sheath click. No dialogue, no music, no text.`
   Cost: **25 credits for 10 s** (~2.5 per second). Takes ~5 minutes.

## Rules
- **Original characters and monsters only.** Never animate someone else's manga page or characters (Teng's Tales of
  Demons and Gods page was declined) — make the same *kind* of scene with our own designs.
- Our hero: swordsman with round glasses + dark teal coat (nod to Teng's anime self).
- Check one frame per second (contact sheet) before showing Teng; say we can't hear the sound.
- Voices on top (Chavz) are added afterwards if the scene needs a line; MAGI-2's own audio stays for SFX.
- Flag the price before generating (rule 15/16).

## Other MAGI-2 tools on Higgsfield
- `hf_mult_motion_control_flash` (Genjutsu Lite): copy the motion of a reference video onto a picture (1080p, ≤30 s).
- `hf_mult_replace_object_flash` (Genjutsu Lite): swap an object in a 4–30 s video for one from a reference image.
- `magi_2` also takes first+last frame, up to 10 image refs, 5 video refs, 5 audio refs (not with start_image).

## The approved test — "temple fight"
- Keyframe job `871fbb6b-1fa4-4313-a31c-4874c356db4a` (nano_banana_2): ruined mountain temple at night, rain,
  lanterns; swordsman in round glasses + teal coat vs stone-plated boar (glowing blue cracks), red-maned serpent on a
  broken gate, bat-imps.
- Video job `e3408826-137c-497b-8f4a-91f737d406b3` (magi_2, 10 s, 1080x1920, audio) → Higgsfield media
  `a25cf238-1576-4cac-8f28-3ef60fed81df`:
  https://d2ol7oe51mr4n9.cloudfront.net/user_37hBVSO3Jh5oiXaNSUdoWjS5xgb/a25cf238-1576-4cac-8f28-3ef60fed81df.mp4
- Beats it hit: roar → charge → leap + white slash → burst of light and rocks → landing + sheath.

## Next idea
Full page-style reel: eye close-up + a confident Chavz line + this fight = 2–3 MAGI-2 clips (~25 credits each).

Local copies: `reference/magi2-temple-fight/magi2-temple-fight-9x16.mp4` and `magi2-temple-fight-keyframe.png`.
