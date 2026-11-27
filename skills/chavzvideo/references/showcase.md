# SHOWCASE mode (was chavz-showcase) — 45–90 s

Turn a tool, repo or idea into a polished Taglish showcase. Approved reference:
`video-projects/yt-skill-showcase/renders/draft-v2.mp4`. Run from `F:\dante\CLAUDE\herk-edit-kit`.
`<V>` = `C:\Users\owner\.claude\skills\chavzvideo`. Uses the reel tools; read
[reel/character-lessons.md](reel/character-lessons.md) before changing anything in the kit.

## First: ask the format
Every time, before any research or work, ask **"16:9 or 9:16?"** — call `mcp__ccd_turn__wrap_up` with that question,
`blocked: true`, and reply buttons labelled exactly `16:9` and `9:16`, then end the turn (else `AskUserQuestion`).
Use the answer for the whole video.

## Showcase rules
- **Length:** recommend the best length, normally about 60 s (~150 words at 2.5 words/s); Teng okays it first.
- **Ending:** one follow-up question (`chavzscript\references\script-rules.md` ending rule).
- **Colour:** Chavz Gold on every render. **Thumbnail** in the video's own format; **upload pack** with every draft.
- **Originality:** for another creator's video, read its full transcript and name the exact product; cover the same
  subject with new wording, hook, order and visuals. Never rebuild their script, shots or graphics. No brand logos,
  no invented features; redrawn screens must match the real docs; invented results labelled `Sample data`; only
  doable-checked and tested claims, said with confidence (see "Test first" in SKILL.md); never call a third-party tool "safe" unless audited.

## Steps
1. **Script:** from the lineup or `/chavzscript … showcase` (for a link: `agent-reach`, or with Teng's okay download
   only the audio to the scratchpad, transcribe locally, delete it). Show title, full script, what was checked, a
   shot plan and anything to review. Stop until approved.
2. **Voice:** `npm run new-video -- <slug>`; `PRODUCTION.json`; ElevenLabs `before`; `creative_generate_speech`
   (`estimate_only` first, one take); subtract `credit_costs`; `creative_get_generations` → `source/voice.mp3`.
3. **Timing + talking clip:** copy `<V>\scripts\tighten_voice.py` to `scripts/` and run it if pauses run long;
   transcribe with `--language tl` to `analysis/voice.whisper.json`; then
   `F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe <V>\scripts\make_talk.py source\voice-tight.wav <seconds> assets\lipsync-sprite.mp4 --words analysis\voice.whisper.json --kit _chavz-kit-higgsfield`
   (about 2 s after the last word for the ending; new English words → `PRON` in `<V>\scripts\word_visemes.py`).
4. **Build:** follow [showcase/build-recipe.md](showcase/build-recipe.md). Each topic gets its own beats, windows
   and captions.
5. **Lip-sync gate:** render + grade to `renders/draft-v1.mp4`, then
   `F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe <V>\scripts\check_lipsync.py source\voice-tight.wav renders\draft-v1.mp4`
   → PASS before sending; check `analysis/lipsync-sheet.png`.
6. **Other checks:** `npx hyperframes@0.7.109 lint .` + plan validator; full-size frames from every placement (in the circle
   the whole head fits, hair to chin); earshot `critique`, −14 to −16 LUFS, no clipping. `VERIFY.md`. Send draft +
   thumbnail + pack with `SendUserFile`; say motion and sound need Teng's eyes and ears.
7. **Final summary** (`<V>\scripts\video_summary.py`, as in reel mode) and **phone gallery**
   ([reel/phone-gallery.md](reel/phone-gallery.md), `type` = `Showcase`). Then SKILL.md "Finishing every video".
