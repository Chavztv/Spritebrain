---
name: chavzloop
description: The user's loop-reel pipeline for the Chavz Facebook page. From a video link it downloads and fully transcribes the source, recommends Lemo-Opuscar style short words ("/chavzloop <link>" = analyze only), then on "/chavzloop <short word>" writes an original Taglish script whose ending runs back into its hook, makes the Chavz voice, builds the film in code with Teng's real sprite Chavz as the small hopping character, and delivers a 9:16 Facebook Reel whose last frame is its first frame. Use whenever the user says /chavzloop, "chavzloop", "loop video", "gawa tayo ng loop", sends a video link to remake as a loop reel, or calls /chavzloop with a style short word (pixel, watercolor, screencast...), even if they do not name the skill.
---

# chavzloop

Turn someone's video into **our own** looping Facebook Reel. The user reviews twice: the script, then the finished video. Everything between runs without re-asking, unless it costs over about 1 US dollar per step.

Work in `F:\dante\CLAUDE\chavzloop\`. One folder per video: `NNN-<style short name>\`, e.g. `002-pixel\` (001 is done as `001-claude-loop-reels\` = `chavzloop-001-screencast`; use the next free number from `I:\SPRITEBRAIN\next-videos\LINEUP.md`). Short names: `I:\SPRITEBRAIN\lemo\STYLE-SHORT-NAMES.md` (same word every time). Until the style is picked, call the folder `NNN-new\` and rename it then. The video's name is **`chavzloop-NNN-<short>`** (files `chavzloop-NNN.mp4` etc. stay as below). If the video came from the lineup (`chavznext`), use its IDEA.md as the brief and set its status there. The user is not a developer: report in plain, short language (English or Taglish, as they write) and give exact paths.

## Standing rules

- **Platform:** Facebook page first (Reels, **1080×1920, 30 fps**, under 60 s). Other platforms only when the user says FB is stable.
- **Original words, always.** Read the whole source transcript, but never paste another creator's full transcript back or reuse it as the script — copyright, and Facebook demonetizes "unoriginal / reused content". Show a breakdown (hook, beats, pace, look), then write our own script. The user's **own** videos may be transcribed and reused word for word.
- **The loop is the point.** The script's last line flows into its first line (e.g. ends on "…kasi—", opens "Lahat ng reel ko…"); the film's **last frame is frame 0**. Gate: `scripts/loopcheck.py` must PASS before delivery.
- **No spoken call to action.** No "comment SKILL / DM": Facebook demotes engagement bait and a CTA breaks the loop. Put "Follow para sa Part 2" as on-screen text that is gone before the final push.
- **How Teng calls it — two calls (Teng 2026-11-11):**
  1. **`/chavzloop <link>` = analyze only.** Do step 1 (download + full transcript) and the BREAKDOWN.md part of step 2, in a folder `NNN-new\`. Then give the **style short words** (from `I:\SPRITEBRAIN\lemo\STYLE-SHORT-NAMES.md`): best one first + two alternates, each with a one-line reason why it fits this video. End with the exact command to copy, e.g. `/chavzloop pixel`. **Stop. No script, no voice, nothing paid.**
  2. **`/chavzloop <short word>` = start production** on the latest `NNN-new\` folder: rename it `NNN-<short>\`, then run steps 2 (script → Teng's review) to 6 in that style. Word not in the list → show the closest matches and ask.
  - Shortcut: `/chavzloop <link> <short word>` = both at once (analyze, then straight into production in that style).
- **Style:** I recommend from the content (memory: lemo-style-from-script); Teng confirms by calling the short word.
- **Voice:** the Chavz voice (`voice_id xQBcWvYBG6iJ8RZdy3Jj`, ElevenLabs `eleven_v4`, one take) unless the user says otherwise. This is the only paid step.
- **Presenter: Teng's real sprite Chavz — never pixelated.** It replaces the style's mascot one-to-one: small (the mascot's width), same moves and spots, with the pose kits (point, cheer, shh, thumbs) and real lip-sync. See [references/sprite-chavz.md](references/sprite-chavz.md) ("What Teng approved").
- **Captions on screen** in the style's caption design (many people watch muted), plus an `.srt`.
- **Facebook safe zones:** nothing important in the top 12% (y < 230) or bottom 22% (y > 1498) of the 1920-px frame.

## 1. Link → full transcript (free, local)

1. `mkdir NNN-slug\..\source\NNN` style: keep sources in `F:\dante\CLAUDE\chavzloop\source\NNN\`.
2. Download: `yt-dlp --no-playlist --restrict-filenames -o "source.%(ext)s" --write-info-json "<link>"` (works for Facebook share links). Read title, uploader, duration from `source.info.json`.
3. Transcribe **all of it** with the local faster-whisper (no credits):
   `F:\dante\CLAUDE\CHAVZ_PHASE1B\venv\Scripts\python.exe -I <skill>\scripts\transcribe.py source\NNN\source.mp4 source\NNN --model medium`
   → `transcript.txt` (every segment, timed) and `words.json`. Read the whole transcript.
4. Look at it: `ffmpeg -i source.mp4 -vf "fps=12/<dur>,scale=270:-1,tile=6x2:padding=4" -frames:v 1 contact.jpg`, then read the image.

## 2. Breakdown + our script → user review #1

For the breakdown, follow [references/edit-anatomy.md](references/edit-anatomy.md) (beat sheet: cut rhythm, captions, punch-ins, on-screen text, sound) — ideas only, never a frame or a word of theirs. For hook options, see the hook library in the `social` skill (`references/short-form-video.md`), then keep our loop rule. Write `NNN-slug\BREAKDOWN.md` (numbers: length, words/second, lines; beat table; look; keep / change / drop) and `NNN-slug\SCRIPT.md` (status `DRAFT — waiting for Teng's approval`; table of spoken line + on-screen title with the key word marked). Rules: Taglish the way Teng talks, about 2.5–3 words/second, ~140 words for ~50 s, numbers spelled out for the voice ("sixty-six"), product names spelled the way they should sound ("Lemo Opuscar"). **Script order (Teng 2026-11-11):** 1) write the draft in English → 2) run the `humanizer` skill on it → 3) translate to Taglish the way Teng talks (casual, short lines, not formal Tagalog) → 4) quick final humanizer-style check on the Taglish (translation can add stiff or formal lines back) → 5) hook from the `social` skill's hook library + our loop rule. Keep the loop line and the voice spellings. Show the breakdown and the full script in chat and ask: approve, or which lines to change. **Wait.**

## 3. Approval → style → Chavz voice

1. The style is the short word Teng called (rule above). Read its `STYLE.md` in the Lemo library (`C:\Users\owner\lemo-opuscar\styles\<slug>\`).
2. Price first: `creative_generate_speech` with `estimate_only: true`, `generations_count: 1`, the exact approved spoken text. Under ~$1 → generate (reuse the `flow_id`). 001 cost 830 credits ≈ $0.14 for 57 s.
3. Subtract `credit_costs` from `F:\dante\CLAUDE\herk-edit-kit\video-projects\_chavz-kit\elevenlabs-credits.json` and log it in `NNN-slug\PRODUCTION.json` (`elevenlabs_credits.before/after`, `paid` list).
4. Get the file: `creative_get_generations` → `full_res_url` → `curl -o NNN-slug\source\voice.mp3`. Transcribe it with `transcribe.py` → `source\words.json` (the word timings drive every beat). Whisper misspells Taglish ("Ipatakita", "Lemmo Opuskar"): that's the transcriber, not the take — listen-check only if a word is really wrong.

## 4. Build the film (Lemo-Opuscar, skill mode)

Follow the `lemo-opuscar` skill and its `AGENTS.md` / `DIRECTOR.md` / `TECHNIQUE.md`, with the project at `NNN-slug\film\`. In short: `TREATMENT.md` first (three structures + choice — make the **loop the ending of the story**, not a trick), then the look, then the build. Details, the Windows fixes, and what went wrong in 001: [references/build-notes.md](references/build-notes.md).

**Living Screencast template = the approved 001 v5:** `F:\dante\CLAUDE\chavzloop\001-claude-loop-reels\film\` (index.html, ui.js, film.js, main.js, chavz.js, chavz\ sprite images, mix.py, build.sh, tools\). Copy it for another Living Screencast reel and rewrite `ui.js` (the screens), `film.js` (the timeline + captions) and the treatment; keep `main.js` (`chavz()` draws the sprite), `chavz.js` (lip-sync visemes) and `mix.py` mechanics. (`presenter.js` is the rejected v2 big-presenter layout — don't use it.) For other styles, build fresh from the style's demo techniques (fetch with `setup.sh demo <slug>` **after** the treatment), still with the small sprite as the character.

**The approved look (001 v5) — reproduce it unless Teng asks otherwise:**
- Small sprite Chavz hopping on real UI elements (title, taskbar, folder, file rows, gallery tiles, task rows), 140 world px wide; poses: cheer on jumps / arms up, point on the wave, shh for the secret; blink + lip-sync; squash-and-stretch on landings with dust; **no idle bob**.
- **Ending:** the last jump lands **back in his own body** — the small Chavz on the title inside the render preview (frame 0) — same size, spot, pose and mouth; he stays there while the camera pushes in until the preview fills the frame = frame 0.
- **Sound:** synthesized band + chiptune blips on jumps/landings, foley, room tone, exact-bar score (loops on the bar line); **no outro woosh**; **voice levelled phrase by phrase** so the last line and last word match the opening (seamless seam).
- No colour grade, generic Facebook "f" icon in the "Follow para sa Part 2" toast, frosted-glass captions at y ≈ 1290.

## 5. Checks → deliver → user review #2

Run all of these and report them in one short list:
- contact sheet every 3 s (`still.mjs --range 0:<DUR>:3` + `sheet.py`), read it, fix in **one** round;
- `ffprobe` (1080×1920, 30 fps), `blackdetect` = 0;
- loudness from `mux.sh`: **−14 LUFS ±1, peak ≤ −1 dB** (see build-notes if it misses);
- `loopcheck.py chavzloop-NNN.mp4` → **PASS**;
- whisper the final mix (`transcribe.py … --model small`) — the voice must read back over the music;
- `grep -rniE "lemo ?lab|opus 5\.5"` finds nothing (no LemoLab credit on the user's films).

Deliver in `NNN-slug\`: `chavzloop-NNN.mp4`, `poster.jpg`, `chavzloop-NNN.srt`, `TREATMENT.md`, `CREDITS`, `PRODUCTION.json`, and `film\` with `build.sh`. Send the MP4 with `SendUserFile`. Tell the user where it is, that `CREDITS` lists the third-party fonts/interfaces and their licences, what the ElevenLabs credits are now (tracked), and ask: approve, or what to change. Only upload/post when the user says so.

## 6. Keep this skill growing

After each video, add what you learned (a fix, a new template, a style that worked for a kind of script) to `references/build-notes.md`, and tell the user in one line what you added.

## SPRITEBRAIN (standing rule, Teng 2026-11-11)

All video assets and rules live in `I:\SPRITEBRAIN` — read `I:\SPRITEBRAIN\SPRITEBRAIN.md` first. After a video is approved or anything is improved, copy it there (run `I:\SPRITEBRAIN\sync.cmd`), update its projects log / change log, and commit. Any Lemo-Opuscar style used: replace its character with Teng's real sprite (`I:\SPRITEBRAIN\lemo\LEMO-CHARACTER-RULE.md`).

## Facebook upload pack (after Teng approves the video and says yes to the pack)

Copy `make_cover.py` and `upload-pack.md` from `F:\dante\CLAUDE\chavzloop\001-claude-loop-reels\` as the template. Cover = approved 9:16 thumbnail look with the real sprite (a pose kit `base.png`, cut out), hook from the script, Chavz Gold grade → `cover.png`; change only HEAD / SUB / BAND / POSE. Pack = title, caption (hook, real links, honest AI note, "Follow para sa Part N"), short caption, 5 hashtags, files, before-posting checks (AI label, no comment bait). **Never credit, tag or name the source link owner** in the pack or post (Teng: they may not be the real owner). Run with `F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe make_cover.py`. Never post — Teng posts.

**Posting for Teng (only when he asks in chat):** hand over to the `chavzsocialmediamanager` skill — its `references/posting-facebook.md` has the proven steps (HQ upload in pieces, caption, cover, AI label, stop for his OK before Post, log the link).

## Output quality (Teng 2026-11-11: "it looks compressed, like 480p — not good")

The normal Lemo mux gives ~2 Mbps, full-range, untagged H.264 — fine on a PC, but Facebook recompresses it soft. **Every video also gets the HQ master and that is the file to post:**
`sh film/tools/fbmaster.sh film/out/video.mp4 chavzloop-NNN.mp4 chavzloop-NNN-HQ.mp4` (copy `fbmaster.sh` from 001's `film	ools\`): H.264 High, 1080×1920, 30 fps, 2-pass ~12 Mbps (max 16), TV range + BT.709 tags, 2-s keyframes, audio copied (already −14 LUFS). Then `loopcheck.py` on the HQ file must PASS. Tell Teng: Facebook shows a low-quality version for the first minutes after posting, and on the phone app he should turn on Settings → Media → "Upload HD" for videos.

**After Teng approves a video and the HQ master, cover and upload pack exist:** put it in the upload queue — `C:\Users\owner\AppData\Local\Programs\Python\Python311\python.exe I:\SPRITEBRAIN\tools\upload_report.py add <the NNN folder> --name chavzloop-NNN-<short> --title "<title>"`. It then shows in `I:\SPRITEBRAIN\FOR UPLOAD\` and in the session-start report until it is posted (see the `chavzsocialmediamanager` skill).

**Scripts from `chavzscript`:** if the lineup idea already has an approved `SCRIPT.md` (made with the `chavzscript` skill), use it as the approved script and go straight to step 3 (style → voice).
