---
name: chavz-reel
description: The user's end-to-end Taglish reel pipeline. Researches trending Claude topics, writes a 30-second script for review, makes the Chavz ElevenLabs voice, builds the talking big-head character, and edits a 9:16 Herk-style reel. Use whenever the user says /chavz-reel, "make a video about...", "find me a topic", "research a topic", "gawa tayo ng video", asks to continue a script in need-to-review, or sends an approved script or Chavz audio for a new reel, even if they do not name the skill.
---

# Chavz reel

Turn a trending Claude topic into a finished 9:16 reel. The user only reviews twice: the script and the final video. Everything between runs without re-asking, unless it costs too much.

Run from `F:\dante\CLAUDE\herk-edit-kit`. That repo's `CLAUDE.md` rules apply here. The user is not a developer: report in plain, short language and give exact paths for anything they must do.

## Standing rules

- **Presenter and voice:** the big-head character with the Chavz voice (`voice_id xQBcWvYBG6iJ8RZdy3Jj`), unless the user says otherwise.
- **Length:** 30 seconds or less, about 75 spoken words. The researcher may ask to go longer when the extra time makes a clearly better video, but only the user can approve it, and it needs that approval before any voice is made, because a longer script costs more and changes the edit.
- **Ending:** always end with a follow-up question, using the ending rule in [references/script-rules.md](references/script-rules.md).
- **Colour:** every render gets the user's Chavz Gold grade, unless they say otherwise. See the Render section of [references/edit-recipe.md](references/edit-recipe.md).
- **Thumbnail:** every reel gets a 9:16 thumbnail, sent for review with each draft. See the Thumbnail section of the edit recipe.
- **Upload pack:** every reel gets a title, description, hashtags, tags and subtitle file, sent for review with each draft. Follow [references/upload-pack.md](references/upload-pack.md).
- **One take.** Make another only when the user asks.
- **Cost:** get `estimate_only` first. Continue on your own up to about 1 US dollar per step; above that, stop and show the price. Never retry a paid generation without asking.
- **Publishing:** never post, upload or schedule. The posting step is on hold.
- **Private files:** the character kit, voice and renders stay in `video-projects/`, which is gitignored. Never commit them or copy them into library examples.

## Where things live

| What | Path |
|---|---|
| Character kit | `video-projects/_chavz-kit/character/` |
| Edit, music and sound examples | `video-projects/_chavz-kit/template/` |
| Script review list | `video-projects/_chavz-review/need-to-review/`, `approved/`, `rejected/` |
| Each video | `video-projects/<slug>/` |
| Python for the character scripts | `F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe` (has numpy, Pillow, scipy) |
| Python for transcription | `.whisper-venv\Scripts\python.exe` |

## Steps

### 1. Research, then stop for review

There are three ways in. All of them use the `chavz-researcher` agent, save a script in `need-to-review/`, and end the same way: show the user the title and full script, then stop. Do not create audio before they approve.

- **Find a topic:** the researcher looks for what is trending about Claude right now.
- **Own topic:** the user names a topic, and the researcher writes it up.
- **Creator link:** the user pastes a link to another creator's content. The researcher analyzes it, checks its claims and writes a better original version. See "Link mode" in [references/script-rules.md](references/script-rules.md).

For a video link, first get the content, because the researcher can only read web pages. Use the `agent-reach` skill for captions or a transcript, then pass that text to the researcher with the link. If you cannot get what the creator said, tell the user and ask them to paste the main points. Do not guess the content from a title.

If the researcher asks to go over 30 seconds, show the user both versions and its reasons from the file. An `approve` on the longer version covers its length. A plain `approve` means the 30-second version, so ask which one if it is unclear.

### 2. Approval starts the voice

When the user approves, move the file to `approved/`. That approval is the go-ahead for ElevenLabs, so do not ask again unless the price is over the limit.

1. Create the project: `npm run new-video -- <slug>`.
2. Take the ElevenLabs balance from `video-projects/_chavz-kit/elevenlabs-credits.json` and save it as `elevenlabs_credits.before` in `PRODUCTION.json`. The connector has no balance tool, so this is a running count. The user approved Claude in Chrome for a live reading: if it is connected, read `Credits used X credits / Y credits` at `elevenlabs.io/app/subscription` in a new tab, close the tab, and save Y minus X in the file. If it is not connected, keep the running count and call it tracked credits. Never ask the user for a screenshot or send them to the website: this is your job.
3. Call `creative_generate_speech` with the Chavz voice, the exact approved script and one take. Use `estimate_only` first. It defaults to 2 takes.
4. Take the exact cost from `credit_costs` in the generation result, subtract it from `balance` in that file, and save the new number. Do this for every paid ElevenLabs call, including retakes.
5. Save the audio to `video-projects/<slug>/source/voice.mp3`. If the file cannot be fetched from the connector, ask the user to save it in `F:\dante\CLAUDE\elevenlabs\`. If the user already made the audio on the website, take the newest file in that folder.

### 3. Transcribe

```powershell
.whisper-venv\Scripts\python.exe scripts\transcribe-local.py video-projects\<slug>\source\voice.mp3 --language tl --output video-projects\<slug>\analysis\voice.whisper.json
```

Compare with the approved script. Whisper misspells Taglish and product names; fix spelling only in display text, and keep the timings.

### 4. Talking character

Run from the project folder:

```powershell
F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe "$HOME\.claude\skills\chavz-reel\scripts\make_talk.py" source\voice.mp3 <seconds> assets\lipsync-sprite.mp4 --words analysis\voice.whisper.json
```

`<seconds>` is the video length, normally the voice length rounded up to the next half second. No images or credits are needed. Read [references/character-lessons.md](references/character-lessons.md) before changing anything in the kit.

### 5. Herk edit

Read `docs/EDITING-PLAYBOOK.md`, `docs/SHORT-FORM.md` and the `short-form-edit` skill, then follow [references/edit-recipe.md](references/edit-recipe.md). Each topic needs its own shots, captions and example cards, so this is custom work on a proven structure.

### 6. Sound

Use earshot effects on real visual moments only, and a local lo-fi bed. Details are in the edit recipe. Keep the voice dominant.

### 7. Check, then stop for final review

Render and grade to `renders/draft-v1.mp4`, then run the lip-sync gate from the project folder on the graded file. This is the most important check, because the user cares about it most. Never send a draft until it says PASS:

```powershell
F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe "$HOME\.claude\skills\chavz-reel\scripts\check_lipsync.py" source\<voice file> renders\draft-v1.mp4
```

Use the same voice file that made the talking clip. If it says FAIL, fix the cause and render again; do not raise a limit to get a pass. Then look at `analysis/lipsync-sheet.png` and confirm each mouth fits its word. Report the gate result to the user, and say that a pass does not prove it looks right: only they can confirm that by watching with sound. If they say it does not match, follow the troubleshooting list in [references/character-lessons.md](references/character-lessons.md).

Then check:

- `npx hyperframes lint .`, the plan validator, and `node ../../scripts/preflight.mjs .` from the project folder. A preflight blocker about root `data-start` with the inline video is known here: lint requires that attribute, and rendering works.
- Sampled frames at full size, including the hook and every split layout.
- Audio: about -16 LUFS, at or under -1 dBTP, no clipping.
- Mouth timing against the voice.

Save the results in `VERIFY.md`, including what no person has reviewed. Make the thumbnail and upload pack, send the draft, thumbnail and pack with `SendUserFile`, and stop. You cannot judge motion from still frames or hear the mix, so say that plainly.

Fix notes, render a new version number, and move old versions to `renders/archive/`. For an audio-only change, copy the video stream rather than re-rendering.

### 8. Final summary

Keep `PRODUCTION.json` in the project from the start, and add every paid step to its `paid` list as `{"step", "amount", "usd"}`, including paid steps the user does by hand. When the user approves the final video, do the same live read if Chrome is connected, save the balance as `elevenlabs_credits.after`, then run this from the project folder, using the time of their topic or link message as the start and their approval as the end:

```powershell
F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe "$HOME\.claude\skills\chavz-reel\scripts\video_summary.py" renders\<final>.mp4 --start <ISO time> --end <ISO time>
```

Find the two times in the session log in `~/.claude/projects/F--dante-CLAUDE-herk-edit-kit/`. Give the user a short summary with: time span, video length, money spent, ElevenLabs credits left before and after, and Claude tokens. Say whether each number is live or tracked. Tracked numbers miss spending outside Claude and plan resets. Say the time includes waiting for their reviews, and that tokens come from local logs and are not a dollar bill.

### 9. Phone gallery

When the user approves the final video, add it to their phone gallery by following [references/phone-gallery.md](references/phone-gallery.md).

### 10. Posting

On hold. When the video is approved, say it is ready and that nothing was posted. Planned later: Metricool Free for TikTok, Instagram, YouTube and a Facebook Page, with a post preview before scheduling.

## Avoid

- Do not open HyperFrames Studio on a project the user did not name. It rewrites tracked HTML.
- Do not use Wav2Lip for this character. It is non-commercial, and the sprite method is the approved one.
- Do not use Magnific Unlimited through automation, and ask before any Magnific job.

## SPRITEBRAIN (standing rule, Teng 2026-11-11)

All video assets and rules live in `I:\SPRITEBRAIN` — read `I:\SPRITEBRAIN\SPRITEBRAIN.md` first. After a video is approved or anything is improved, copy it there (run `I:\SPRITEBRAIN\sync.cmd`), update its projects log / change log, and commit. Any Lemo-Opuscar style used: replace its character with Teng's real sprite (`I:\SPRITEBRAIN\lemo\LEMO-CHARACTER-RULE.md`).
