# REEL mode (was chavz-reel) — 30-second talking big-head reel

Turn an approved script into a finished 9:16 reel. Run from `F:\dante\CLAUDE\herk-edit-kit` (that repo's `CLAUDE.md`
rules apply). `<V>` = `C:\Users\owner\.claude\skills\chavzvideo`.

## Reel rules
- **Length:** 30 seconds or less, about 75 spoken words. A longer version needs Teng's approval before any voice.
- **Ending:** one follow-up question (ending rule in `chavzscript\references\script-rules.md`), never a comment gate.
- **Colour:** every render gets the Chavz Gold grade unless Teng says otherwise (Render section of the edit recipe).
- **Thumbnail + upload pack** with every draft (see SKILL.md "Finishing every video" and
  [reel/upload-pack.md](reel/upload-pack.md)).
- **Private files:** kit, voice and renders stay in `video-projects/` (gitignored). Never commit or copy them into
  library examples.

## Where things live
| What | Path |
|---|---|
| Talking kit (approved) | `video-projects/_chavz-kit-higgsfield/` (outfits: `_chavz-kit-higgsfield-<outfit>`) |
| Edit, music and sound examples | `video-projects/_chavz-kit/template/` |
| Each video | `video-projects/<slug>/` |
| Python for the character scripts | `F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe` |
| Python for transcription | `.whisper-venv\Scripts\python.exe` |

## Steps
1. **Script:** from the lineup (approved `SCRIPT.md`) or written now with `/chavzscript … reel`. Stop for Teng's
   approval before any audio.
2. **Voice:** `npm run new-video -- <slug>`; `PRODUCTION.json` with the ElevenLabs balance as `before` (live read at
   `elevenlabs.io/app/subscription` in a new Chrome tab if Claude in Chrome is connected, else the tracked file);
   `creative_generate_speech` (`estimate_only` first, one take — it defaults to 2); subtract `credit_costs`; save to
   `source/voice.mp3`.
3. **Transcribe:** `.whisper-venv\Scripts\python.exe scripts\transcribe-local.py video-projects\<slug>\source\voice.mp3 --language tl --output video-projects\<slug>\analysis\voice.whisper.json`.
   Fix spelling only in display text; keep the timings.
4. **Talking character** (from the project folder):
   `F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe <V>\scripts\make_talk.py source\voice.mp3 <seconds> assets\lipsync-sprite.mp4 --words analysis\voice.whisper.json --kit _chavz-kit-higgsfield`
   Read [reel/character-lessons.md](reel/character-lessons.md) before changing anything in the kit. New English words
   go into `PRON` in `<V>\scripts\word_visemes.py`.
5. **Herk edit:** read `docs/EDITING-PLAYBOOK.md`, `docs/SHORT-FORM.md` and the `short-form-edit` skill, then follow
   [reel/edit-recipe.md](reel/edit-recipe.md). Each topic needs its own shots, captions and example cards.
6. **Sound:** earshot effects on real visual moments only, a local lo-fi bed, voice dominant.
7. **Lip-sync gate** — render and grade to `renders/draft-v1.mp4`, then
   `F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe <V>\scripts\check_lipsync.py source\<voice file> renders\draft-v1.mp4`.
   Never send a draft until it says PASS; fix the cause, never raise a limit. Look at `analysis/lipsync-sheet.png`.
   A pass doesn't prove it looks right — only Teng can confirm with sound.
8. **Other checks:** `npx hyperframes@0.7.109 lint .`, the plan validator, `node ../../scripts/preflight.mjs .` (the root
   `data-start` blocker with the inline video is known); full-size frames incl. the hook and every split layout;
   audio about −16 LUFS, ≤ −1 dBTP. Results in `VERIFY.md`, incl. what no person reviewed. Send draft + thumbnail +
   pack with `SendUserFile` and stop. New version per round of notes; old ones to `renders/archive/`; audio-only
   changes copy the video stream.
9. **Final summary** after approval: ElevenLabs `after`, then
   `F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe <V>\scripts\video_summary.py renders\<final>.mp4 --start <ISO> --end <ISO>`
   (times from the session log in `~/.claude/projects/F--dante-CLAUDE-herk-edit-kit/`). Report time span, length,
   money, credits before/after, tokens; say what is live vs tracked.
10. **Phone gallery:** follow [reel/phone-gallery.md](reel/phone-gallery.md). Then SKILL.md "Finishing every video".

## Avoid
- Don't open HyperFrames Studio on a project Teng didn't name (it rewrites tracked HTML).
- Don't use Wav2Lip for this character (non-commercial; the sprite method is the approved one).
- Don't use Magnific Unlimited through automation; ask before any Magnific job.
