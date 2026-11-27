---
name: chavzvideo
description: Makes every Chavz video, in three modes. LOOP = a 9:16 Facebook loop reel built in code in a Lemo-Opuscar style with Teng's real sprite as the small hopping character, last frame = first frame (was chavzloop; video 001). REEL = a 30-second talking big-head reel in the Herk HyperFrames edit (was chavz-reel). SHOWCASE = a 45–90 second showcase with the big-head in changing placements, 16:9 or 9:16 (was chavz-showcase). Handles the source link, approved script, Chavz voice, build, checks, HQ master, cover and upload pack. Use whenever the user says /chavzvideo, /chavzloop, /chavz-reel, /chavz-showcase, "chavzloop", "loop video", "gawa tayo ng loop", "gawa tayo ng video", "make a video about…", "make the video", "showcase video", "make a longer video", sends a video link to remake, or calls a style short word (chavzsquare, pixel, watercolor, screencast…) for a video, even if they do not name the skill.
---

# chavzvideo — make the video

One skill, three modes. Read `I:\SPRITEBRAIN\SPRITEBRAIN.md` first (standing rules). Teng is not a developer:
plain, short English or Taglish, exact paths. `<V>` below = `C:\Users\owner\.claude\skills\chavzvideo`.

| Mode | Call | What it makes | Full steps |
|---|---|---|---|
| **loop** (default for links and style words) | `/chavzvideo loop <link>` · `/chavzvideo <style word>` · old `/chavzloop …` | ~50–57 s 9:16 FB loop reel, Lemo style, small sprite, last frame = frame 0 | [references/loop.md](references/loop.md) |
| **reel** | `/chavzvideo reel [topic]` · old `/chavz-reel` | ≤30 s talking big-head reel, Herk HyperFrames edit, Chavz Gold | [references/reel.md](references/reel.md) |
| **showcase** | `/chavzvideo showcase [topic/link]` · old `/chavz-showcase` | 45–90 s showcase, big-head placements, asks 16:9 or 9:16 first | [references/showcase.md](references/showcase.md) |

Not sure which mode → ask in one line (loop / reel / showcase). Read the chosen mode's file before doing anything.

## ⭐ Our own styles — `I:\SPRITEBRAIN\CHAVZ STYLE THEME\` (Teng, 2026-11-12)
**spriteoriginalcharacter** (old name `screencast`, the 001 look) → inside it **square head** (`squarehead`, old name
`chavzsquare`) = the default below; also inside it **green maestro** (`greenmaestro`, 9:16 tips reel: full Chavz ↔ black cards with one green word, guide `...\spriteoriginalcharacter\green-maestro\STYLE.md`). **box style** → **box violet** (`boxviolet`) = archive
footage in black-and-white boxes, violet bands, counters, orchestral score; and **box pink** (`boxpink`, the approved
Mahal test: pink/black/white/lime, bold black outline on white text, v8 lip-sync, big-intro Chavz jump). Guides +
templates: `I:\SPRITEBRAIN\CHAVZ STYLE THEME\box style\box violet\STYLE.md` and `...\box style\box pink\STYLE.md`.
**Every video, any style, uses the brand rule `I:\SPRITEBRAIN\brand\BRAND-STYLE.md`** (light violet · white · yellow · black, gold-bordered hero words, violet
word-highlight captions). Fixes: screenshots first; render only on Teng's OK.

## ⭐ House style: SQUARE HEAD (was chavzsquare) — the look of every video (Teng, 2026-11-11)
**Every loop reel is made in `chavzsquare` unless Teng names another style.** It is the approved look of
chavzloop-002 v2: Living Screencast + Teng's real sprite + the **square-head section on the beat** + **red lining**
on the square head and every caption + low flashing chapter labels + phone-safe framing + the "back into his body"
loop ending + the synthesized score, −14 LUFS, HQ master.
- **Full step-by-step guide (read it before building):** `I:\SPRITEBRAIN\CHAVZ STYLE THEME\spriteoriginalcharacter\square head\STYLE.md`
- **Template code to copy:** `I:\SPRITEBRAIN\CHAVZ STYLE THEME\spriteoriginalcharacter\square head\template\` (README inside)
- **Reference film:** `I:\SPRITEBRAIN\projects\chavzloop-002-screencast\` (v2)
- When Teng picks another Lemo style (pixel, chalk…), still carry over the Chavz upgrades that fit: real sprite,
  square-head section on the beat, red-lined captions, low chapter labels, phone-safe zone, loop ending, HQ master.
- **Seamless ending, every loop (SPRITEBRAIN rule 10):** the script's last line stops on a cut-off connecting word ("Kasi—", "Kaya—", "Dahil—", "Pero—"… any that joins line 1 naturally)
  and line 1 finishes it; no word is said twice at the seam ("Kasi sa Tagalog—" + "Sa Tagalog…" is wrong). Check
  the approved script's seam before making the voice; last frame = frame 0; run the loop check on every render.
- Video names: `chavzloop-NNN-squarehead` (box violet: `chavzloop-NNN-boxviolet`, box pink: `chavzloop-NNN-boxpink`).

## The flow between our 3 skills
`/chavzscript` writes and approves the script → **`/chavzvideo` builds the video** → `/chavzmanager` lines it up,
posts it and tracks it. If the lineup idea already has an approved `SCRIPT.md` (from `chavzscript`), use it and skip
this skill's script step. If there is no script yet, write it **with the `chavzscript` skill's rules**
(`C:\Users\owner\.claude\skills\chavzscript\SKILL.md`: English draft → humanizer → Taglish → final check → hook +
loop/payoff) and get Teng's approval before any voice is made.

## Test first (Teng's rule)
Before any paid step (voice, images), run the script's **test plan** (`IDEA.md` → `## Test plan`) for real and confirm every claim works. Save the proof (screenshots, output, files) in `I:\SPRITEBRAIN\next-videos\NNN-…\proof\` (and later the project folder). Passes → make the video; the script may now say "tinest namin". Fails → fix the script with Teng or drop it — nothing paid is spent. A test that needs money or an account we don't have: ask Teng first.

## Rules for every mode
- **Teng reviews twice:** the script, then the finished video. Everything between runs without re-asking unless a
  step costs over about 1 US dollar. Paid tools: `estimate_only` / `simulate_cost` first; one take; never retry a
  paid generation without asking.
- **Lip-sync (standard v8, Teng 2026-11-12, every video):** library mouths → `tools/build_talk_frames.py`;
  timing → `tools/taglish_lipsync.py <chars.json or words.json> mouth.json --wav voice.wav` (letter by letter,
  silence gate, soft `mid` for every "a", no smile/tongue/scream mouths, 0.05 s lead). New voices: prefer
  `tools/eleven_tts_timestamps.py` (exact char times). Check with a solo render (`?solo=1`) first.
- **Where Chavz stands (SPRITEBRAIN rule 13, every mode and style):** big in empty space; always ON TOP of the
  caption, never behind it (jumps and square head too); never covering words. Check every still before showing Teng.
- **No source labels on screen (SPRITEBRAIN rule 14, every style):** no "PHOTO · …", "FILM · …", "B-ROLL · …" tags on the
  picture; licence credits go in `CREDITS` and the post caption.
- **Voice:** the Chavz voice, ElevenLabs `voice_id xQBcWvYBG6iJ8RZdy3Jj` (`eleven_v4`). Subtract every
  `credit_costs` from `F:\dante\CLAUDE\herk-edit-kit\video-projects\_chavz-kit\elevenlabs-credits.json` and log it
  in the project's `PRODUCTION.json` (`elevenlabs_credits.before/after`, `paid` list). Never ask Teng for a
  screenshot of ElevenLabs.
- **Character:** Teng's real sprite only — never pixelated, never redrawn. Loop mode: the small sprite replaces the
  style's mascot (`I:\SPRITEBRAIN\lemo\LEMO-CHARACTER-RULE.md`). Reel/showcase: the approved Higgsfield talking kit
  (`--kit _chavz-kit-higgsfield`; outfits only when asked).
- **Original words; never credit, tag or name a source link's owner** in the video, caption or pack (they may not
  be the real owner). Internal `CREDITS` / `BREAKDOWN.md` may record where the idea came from.
- **No spoken call to action, no comment bait.** Loop: "Follow para sa Part N" is on-screen text only.
- **Facebook first**, 1080×1920 30 fps for 9:16; safe zones: nothing important above y 230 or below y 1498, and keep text + sprite between x ≈ 100 and 980 (phones crop the sides). Chapter labels lower-centre (y ≈ 1150), not top-left.
- **Square head (Teng 2026-11-11):** loop reels get a ~10 s square-head section where the sprite morphs into his head in a rounded square and back, both morphs on a music beat (see `references/loop/build-notes.md`, 002 v2).
- **Never post, upload or schedule** — that's `/chavzmanager`, and only on Teng's OK.

## Finishing every video (all modes)
1. **HQ master — this is the file to post.** `sh film/tools/fbmaster.sh <picture.mp4> <final.mp4> <name>-HQ.mp4`
   (copy `fbmaster.sh` from `F:\dante\CLAUDE\chavzloop\001-claude-loop-reels\film\tools\`): H.264 High, 2-pass
   ~12 Mbps, TV range + BT.709, 2-s keyframes, audio copied. The plain ~2 Mbps mux looked like 480p on Facebook.
   Loop mode: `loopcheck.py` must PASS on the HQ file too.
1b. **Into Teng's phone gallery (automatic, every HQ incl. trials):** phone copy + poster → the Chavz Video Gallery Inbox, and read his Approve/Fix answers there. Steps: [references/gallery.md](references/gallery.md).
2. **Cover — DEFAULT = style "F" (Teng loved it, 2026-11-19):** yellow/black brand stripes, the video's real screen on top,
   Teng's BIG reaction face in the middle, black band with 2 bold lines. One command, free:
   `C:\Users\owner\lemo-opuscar\.venv\Scripts\python.exe I:\SPRITEBRAIN\tools\make_cover.py <HQ.mp4> <sec> <x0,y0,x1,y1> "LINE 1" "LINE 2" <project>\cover.png pose=<reaction> [left=timeline|<image>]`
   `left=` → "versus" layout (old way ✗ VS the video's screen ✅, lines ❌/✅); without it → single screen, lines 🤯/⚡.
   **Vary the reaction every video** (surprised, thinking, point-up, arms-crossed, facepalm, sad, shrug; never twice in a
   row; no big toothy grin). Pick the frame + crop with the video's most striking screen; read the result before using it.
   Examples: `I:\SPRITEBRAIN\social\covers-F-001-002-008.jpg`. Keep it simple (extra effects were "too much").
   Alternatives for variety only: `tools\make_cover_oldstyle.py` (neon old-page look; reference `social\old-page-thumbnails\`)
   and `tools\cover_variants.py` (B big face, C, D, E). **Optional AI art** (Teng's OK to use Magnific/Higgsfield) via
   `make_cover_oldstyle.py art=<image>` — only when he asks. Free recipe (proven on 008): magnific.com/app in Teng's Chrome → Image Generator →
   Google Nano Banana 2.1, reference = `character/master/master-on-white.jpg`, 3:4, **1K**, ∞/Relax **ON** (button must say
   "Credit-free generations") → prompt "@img1 the same man … glowing holographic AI version of himself … <the video's topic
   floating around him> … neon rings, navy background, mouth closed, no text/logos" → fetch the file with the Magnific
   connector (`creations_search` full=true → `url`, then curl; reading is free) into `<project>/cover-art/`.
   (Old cream "Chavz Gold" `make_cover.py` = retired; 001/002 originals kept as `cover.png` history.)
   Showcase 16:9 → the 16:9 thumbnail template in the kit.
3. **Upload pack** (`upload-pack.md`): title, caption (hook, real links only, honest AI note, "Follow para sa Part N"
   when promised), short caption, 5 hashtags, files, before-posting checks (AI label ON, no comment bait). Format:
   001's `upload-pack.md`; reel/showcase detail in `references/reel/upload-pack.md`.
4. **Into the upload queue** once Teng approves the video:
   `C:\Users\owner\AppData\Local\Programs\Python\Python311\python.exe I:\SPRITEBRAIN\tools\upload_report.py add <project folder> --name <video name> --title "<title>"`
   Video names: `chavzloop-NNN-<style short>` for loops (short words in `I:\SPRITEBRAIN\lemo\STYLE-SHORT-NAMES.md`),
   the project slug for reel/showcase.
5. **Save:** update the lineup row (✔️ done) in `I:\SPRITEBRAIN\next-videos\LINEUP.md`, the SPRITEBRAIN projects
   log + change log, run `I:\SPRITEBRAIN\sync.cmd`. Then ask Teng if everything is done, and hand posting to
   `/chavzmanager`.
6. **Keep the skill growing:** add what was learned (a fix, a template, a style that worked) to the mode's notes
   (`references/loop/build-notes.md`, `references/reel/edit-recipe.md`, `references/showcase/build-recipe.md`) and
   tell Teng in one line.

## Files in this skill
- `references/loop.md`, `reel.md`, `showcase.md` — the full steps per mode.
- `references/loop/` — build-notes (Windows fixes, loop method, 001 lessons), sprite-chavz (kits, poses, what Teng
  approved), edit-anatomy (breaking down a source edit, MIT).
- `references/reel/` — character-lessons, edit-recipe, upload-pack, phone-gallery. `references/showcase/` — build-recipe.
- `scripts/` — transcribe.py, loopcheck.py, build_pose_kit.py (loop); make_talk.py, word_visemes.py, build_swaps.py,
  check_lipsync.py, tighten_voice.py, video_summary.py (reel/showcase).
