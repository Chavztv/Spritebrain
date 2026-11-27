---
name: chavz-showcase
description: The user's longer Taglish showcase video pipeline, about 45-90 seconds, with the big-head character in changing placements, redrawn screen walkthroughs, the Chavz voice and a Living Screencast style look. Use whenever the user says /chavz-showcase, "showcase video", "make a longer video", "gawa tayo ng showcase", or wants to explain a tool, repo, skill or product in a video longer than a 30-second reel, even if they do not name the skill. Use /chavz-reel instead for reels of 30 seconds or less.
---

# Chavz showcase

Turn a tool, repo or idea into a polished 45-90 second Taglish video that shows what a video can do. The approved reference is `video-projects/yt-skill-showcase/renders/draft-v2.mp4`.

Run from `F:\dante\CLAUDE\herk-edit-kit`. That repo's `CLAUDE.md` rules apply. The user is not a developer: report in plain, short language.

This skill shares its tools with `chavz-reel`. Paths below use `<reel>` for `~/.claude/skills/chavz-reel`. Read `<reel>/references/character-lessons.md` before changing anything in the character kit.

## First: ask the format

Every time this skill starts, before any research, link reading or other work, ask which format the video should be. Neither format is the default, so ask even when the request seems to imply one. Ask with two buttons labelled exactly `16:9` and `9:16`: call `mcp__ccd_turn__wrap_up` with the question "16:9 or 9:16?", `blocked: true`, and those two labels as reply actions, then end the turn. If that tool is not available, use `AskUserQuestion` with the same two options. Start step 1 only after the user answers, and use that format for the whole video.

## Standing rules

- **Presenter and voice:** the big-head character with the Chavz voice (`voice_id xQBcWvYBG6iJ8RZdy3Jj`), unless the user says otherwise.
- **Language:** always natural Taglish, even from English sources.
- **Ending:** always end with a follow-up question, using the ending rule in `<reel>/references/script-rules.md`.
- **Length:** recommend the length that makes the best video, normally about 60 seconds, and get the user's okay before writing it.
- **Colour:** every render gets the user's Chavz Gold grade, unless they say otherwise. See the Render section of the build recipe.
- **Thumbnail:** every video gets a thumbnail in its own format, 16:9 or 9:16, sent for review with each draft. See the Thumbnail section of the build recipe.
- **Upload pack:** every video gets a title, description, hashtags, tags and subtitle file, sent for review with each draft. Follow `<reel>/references/upload-pack.md`.
- **One take.** Make another only when the user asks.
- **Cost:** get `estimate_only` first. Continue on your own up to about 1 US dollar per step; above that, stop and show the price. Never retry a paid generation without asking.
- **ElevenLabs is your job:** never ask the user for a screenshot or send them to the website.
- **Publishing:** never post, upload or schedule.
- **Private files:** keep the kit, voice and renders in `video-projects/`, which is gitignored.

## Originality

Make original videos only. When the user sends another creator's video, analyze it carefully first: read the full transcript and caption, and name the exact product or tool. Then the video can cover the same subject and facts, with new wording, hook, order and visuals. Do not translate, reword or rebuild a creator's script, shots or graphics, even when asked to make it identical, unless the user says they own it or have the creator's permission. Explain why briefly and offer the original version.

Never show a brand logo or an invented feature. Screens are redrawn, so every command and label must match the product's real documentation. Label invented results `Sample data`. If a tool has not been tested, say so in the video. Do not call a third-party tool safe unless it was audited.

## Steps

### 1. Research, then stop for review

Use the `chavz-researcher` agent. For a video link, first get the content: use the `agent-reach` skill, or with the user's okay download only the audio to the scratchpad, transcribe it locally and delete it. Tell the researcher the approved length, because its 75-word limit does not apply here. Use about 2.5 words a second, so about 150 words for 60 seconds.

Show the user the title, full script, what was checked, a shot plan and anything to review. Stop until they approve.

### 2. Approval starts the voice

1. Move the file to `_chavz-review/approved/`, and run `npm run new-video -- <slug>`.
2. Create `PRODUCTION.json` with the `paid` list and `elevenlabs_credits`.
3. If Claude in Chrome is connected, read `Credits used X credits / Y credits` at `elevenlabs.io/app/subscription` in a new tab, close it, and save Y minus X as `before`. Otherwise use `video-projects/_chavz-kit/elevenlabs-credits.json` and call it tracked.
4. Call `creative_generate_speech` with `estimate_only` first, then one take. Subtract the exact `credit_costs` from that file.
5. Fetch the audio with `creative_get_generations`, and save it to `source/voice.mp3`.

### 3. Time it and build the talking clip

From the project folder, copy `<reel>/scripts/tighten_voice.py` to `scripts/` and run it if pauses run long. Then transcribe from the repo root, with `--language tl`, to `analysis/voice.whisper.json`. Fix spelling only in display text.

```powershell
F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe "$HOME\.claude\skills\chavz-reel\scripts\make_talk.py" source\voice-tight.wav <seconds> assets\lipsync-sprite.mp4 --words analysis\voice.whisper.json
```

Allow about 2 seconds after the last word for the ending. Add new English words to `PRON` in `<reel>/scripts/word_visemes.py`.

### 4. Build the video

Follow [references/build-recipe.md](references/build-recipe.md). Each topic gets its own beats, windows and captions.

### 5. Lip-sync gate

Render and grade to `renders/draft-v1.mp4`, then run this from the project folder on the graded file. Never send a draft until it says PASS. If it fails, fix the cause and render again; do not raise a limit.

```powershell
F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe "$HOME\.claude\skills\chavz-reel\scripts\check_lipsync.py" source\voice-tight.wav renders\draft-v1.mp4
```

Then look at `analysis/lipsync-sheet.png`, and confirm each mouth fits its word.

### 6. Other checks, then stop for review

- `npx hyperframes lint .` and the plan validator. A preflight blocker about root `data-start` with the inline video is known.
- Frames at full size from every placement. In the circle, the whole head must fit, from hair to chin.
- Earshot `critique`, loudness about -14 to -16 LUFS, no clipping.

Save results in `VERIFY.md`, including what no person has reviewed. Make the thumbnail and the upload pack, then send the draft, thumbnail and pack together with `SendUserFile`. Say what you could not judge: motion and sound need the user's eyes and ears. Render a new version for each round of notes, and move old ones to `renders/archive/`.

### 7. Final summary

When the user approves, read the ElevenLabs balance again and save `after`. Then run `<reel>/scripts/video_summary.py` with the start and end times from the session log. Report time span, video length, money, ElevenLabs credits before and after, and Claude tokens. Say the time includes reviews, and whether credits are live or tracked. Then say nothing was posted.

### 8. Phone gallery

When the user approves the final video, add it to their phone gallery by following `<reel>/references/phone-gallery.md`, with `type` set to `Showcase`.

## SPRITEBRAIN (standing rule, Teng 2026-11-11)

All video assets and rules live in `I:\SPRITEBRAIN` — read `I:\SPRITEBRAIN\SPRITEBRAIN.md` first. After a video is approved or anything is improved, copy it there (run `I:\SPRITEBRAIN\sync.cmd`), update its projects log / change log, and commit. Any Lemo-Opuscar style used: replace its character with Teng's real sprite (`I:\SPRITEBRAIN\lemo\LEMO-CHARACTER-RULE.md`).
