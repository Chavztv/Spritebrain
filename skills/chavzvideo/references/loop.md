# LOOP mode (was chavzloop) — approved on video 001

Turn a link or a lineup script into **our own** looping Facebook Reel built in code with Lemo-Opuscar. Work in
`F:\dante\CLAUDE\chavzloop\`, one folder per video: `NNN-<style short>\` (e.g. `002-pixel\`; 001 is
`001-claude-loop-reels\` = `chavzloop-001-screencast`). Number = next free number in
`I:\SPRITEBRAIN\next-videos\LINEUP.md`. Until the style is picked the folder is `NNN-new\`; rename it then.
`<V>` = `C:\Users\owner\.claude\skills\chavzvideo`.

## How Teng calls it (two calls)
1. **`/chavzvideo loop <link>`** (or old `/chavzloop <link>`) = **analyze only**: step 1 + the breakdown in step 2,
   in `NNN-new\`. Then give the **style short words**: best first + two alternates, one-line reason each, and the
   exact command to copy, e.g. `/chavzvideo pixel`. **Stop. No script, no voice, nothing paid.**
2. **`/chavzvideo <style word>`** (`chavzsquare` is the default when Teng gives none) (or old `/chavzloop <style word>`) = **start production** on the latest `NNN-new\`:
   rename it `NNN-<short>\`, then steps 2–5 in that style. Word not in the list → closest matches, ask.
   Shortcut: `/chavzvideo loop <link> <style word>` = both at once.
From the lineup with an approved `SCRIPT.md`: skip steps 1–2, go to step 3.

## Loop rules
- **The loop is the point.** The script's last line runs into its first line (001: ends "…kasi—", opens "Lahat ng
  reel ko…"); the film's **last frame is frame 0**. Gate: `<V>\scripts\loopcheck.py` must PASS.
- Captions on screen in the style's caption design, plus an `.srt`.
- Read the whole source transcript, but never reuse it as the script. Teng's own videos may be reused word for word.

## 1. Link → full transcript (free, local)
1. Sources go in `F:\dante\CLAUDE\chavzloop\source\NNN\`.
2. `yt-dlp --no-playlist --restrict-filenames -o "source.%(ext)s" --write-info-json "<link>"` (works for Facebook
   share links). Read title, uploader, duration from `source.info.json`.
3. `F:\dante\CLAUDE\CHAVZ_PHASE1B\venv\Scripts\python.exe -I <V>\scripts\transcribe.py source\NNN\source.mp4 source\NNN --model medium`
   → `transcript.txt` + `words.json`. Read all of it.
4. `ffmpeg -i source.mp4 -vf "fps=12/<dur>,scale=270:-1,tile=6x2:padding=4" -frames:v 1 contact.jpg`, then read it.

## 2. Breakdown + our script → Teng's review #1
Breakdown with [loop/edit-anatomy.md](loop/edit-anatomy.md) (cut rhythm, captions, punch-ins, on-screen text,
sound) — ideas only. Write `BREAKDOWN.md` (length, words/second, beat table, look, keep/change/drop). Write
`SCRIPT.md` with the **`chavzscript` skill's rules** (English draft → humanizer → Taglish → check → hook + loop),
~140 words for ~50 s, numbers spelled out, names spelled as spoken. Show breakdown + script, ask: approve or which
lines to change. **Wait.**

## 3. Approval → style → voice
1. Read the style's `STYLE.md` in `C:\Users\owner\lemo-opuscar\styles\<folder>\`.
2. `creative_generate_speech` with `estimate_only: true`, `generations_count: 1`, the exact approved text; under
   ~$1 → generate (reuse `flow_id`). 001: 830 credits ≈ $0.14 for 57 s. Log credits (see SKILL.md).
3. `creative_get_generations` → `full_res_url` → `curl -o source\voice.mp3`; transcribe with `transcribe.py` →
   `source\words.json` (the word timings drive every beat). Whisper misspells Taglish — that's the transcriber.

## 4. Build the film (Lemo-Opuscar, skill mode)
Follow the `lemo-opuscar` skill (`AGENTS.md` / `DIRECTOR.md` / `TECHNIQUE.md`), project at `NNN-<short>\film\`:
`TREATMENT.md` first (three structures + choice — make the **loop the ending of the story**), then the look, then
the build. Windows fixes and 001 lessons: [loop/build-notes.md](loop/build-notes.md). Sprite kits and poses:
[loop/sprite-chavz.md](loop/sprite-chavz.md).

**House style `chavzsquare` (default) = approved 002 v2:** copy `I:\SPRITEBRAIN\CHAVZ STYLE THEME\spriteoriginalcharacter\square head\template\` and follow its `STYLE.md` step by step (§10 = how to make a new one). The older **Living Screencast template = approved 001 v5:** `F:\dante\CLAUDE\chavzloop\001-claude-loop-reels\film\`. Copy it;
rewrite `ui.js` (screens), `film.js` (timeline + captions) and the treatment; keep `main.js` (`chavz()` draws the
sprite), `chavz.js` (lip-sync visemes) and `mix.py`. (`presenter.js` = rejected v2 layout, don't use.) Other styles:
build fresh from the style's demo (`setup.sh demo <slug>` **after** the treatment), still with the small sprite.
Ready-made style templates (when built) live in `I:\SPRITEBRAIN\lemo\styles-ready\`.

**The approved look (001 v5) — reproduce unless Teng asks otherwise:**
- Small sprite hopping on real UI elements, 140 world px wide; poses: cheer on jumps, point on the wave, shh for the
  secret; blink + lip-sync; squash-and-stretch landings with dust; **no idle bob**.
- **Ending:** the last jump lands **back in his own body** at frame 0's spot — same size, spot, pose, mouth; camera
  pushes in until the preview fills the frame = frame 0.
- **Sound:** synthesized band + chiptune blips on jumps/landings, foley, room tone, exact-bar score; **no outro
  woosh**; **voice levelled phrase by phrase** so the last line matches the opening.
- No colour grade on loops; generic Facebook "f" in the "Follow para sa Part 2" toast; frosted captions at y ≈ 1290.

## 5. Checks → deliver → Teng's review #2
- contact sheet every 3 s (`still.mjs --range 0:<DUR>:3` + `sheet.py`), read it, fix in **one** round;
- `ffprobe` 1080×1920 30 fps, `blackdetect` = 0;
- loudness from `mux.sh`: **−14 LUFS ±1, peak ≤ −1 dB**;
- `<V>\scripts\loopcheck.py chavzloop-NNN.mp4` → **PASS**;
- whisper the final mix (`transcribe.py … --model small`) — the voice reads back over the music;
- `grep -rniE "lemo ?lab|opus 5\.5"` finds nothing.
Deliver in the folder: `chavzloop-NNN.mp4`, `poster.jpg`, `.srt`, `TREATMENT.md`, `CREDITS`, `PRODUCTION.json`,
`film\` with `build.sh`. Send the MP4 with `SendUserFile`; say credits left (tracked); ask approve or change. Then
the "Finishing every video" steps in SKILL.md (HQ master, cover, pack, queue, save).
