# Realism Content — the full workflow

Tools: **Higgsfield** (connector, Ultimate plan) for the picture, clips, edit and score · **ElevenLabs** (connector)
for voices · Higgsfield **sandbox** (`sandbox_exec`, has ffmpeg, python, faster-whisper) for all audio work ·
device bridge to save into SPRITEBRAIN.

Time for episode 1: about half a day with fixes. Cost: see `COSTS.md`.

---

## Phase A — Idea and script (free)

1. Pick a tiny story with **one problem → one magic moment → one payoff** (Deadline: wife's video is lost →
   Dante's "secret weapon" light burst → finished video at dawn, "Walang imposible… basta may AI.").
2. Write the script with `SCRIPT-TEMPLATE.md`: 3 scenes, 6–8 short lines, ~40 s, last line is the hook/brand line.
3. Show Teng the script; he approves.

## Phase B — Start /short-drama on Higgsfield

1. `get_preset_instructions { preset: "/short-drama" }` → gives the run id and the gates. Work folder in the
   sandbox: `~/short-drama/<title>-<id>/` with `script.txt`, `plan.json`.
2. Answers Teng gave (keep the same unless he says otherwise):
   - Quality: **480p draft** (~3 credits / second for the clips).
   - Mode: **Full auto** (plan_shown user_words must be exactly "Full auto").
   - Edit: **"Tighter cut, name cards, subtitles + music (about 4 credits) (recommended)"**.
   - Style: **`realism_cinematic`** ("Use this style for the whole series").
   - Aspect: **Vertical 9:16**.
   - Age: Teng is 36 — but `check.py` needs the user's own words naming the character with the age, so leave ages
     **null** (protected) unless he types e.g. "Dante is 36".
3. Faces: Teng uploads each real photo with `media_upload_widget` (one call, nothing else in that turn). Use the
   returned media_id as the character's face. Episode 1: Dante face `677be967-…`, Heidi face `dd60b676-…`.
4. `check.py` gates in order: plan → pictures → clips → price → sent → stage → film → edited → close.
   Fix what it reports (see `LESSONS.md` for the usual ones).

## Phase C — Pictures (≈18 credits)

Character sheets (face + outfit), locations (street, editing room), props (glasses, laptop). Approve looks, then
clips.

## Phase D — Clips (≈129 credits at 480p)

- **Max one clip per started 15 s** of film → episode 1 = 3 clips: n1 street 5 s, n2 room 27 s, n3 dawn 11 s.
- Prompts are built by `template/build_prompts.py` from the blocks in `PROMPT-RECIPE.md` (lighting per location,
  lens look, shot list with exact seconds, quoted lines with voice directions, music/SFX restrictions).
- One action per shot. A protected (no-age) person can't have certain poses ("on her lap" refused → "held flat in both hands").
- Model: `seedance_2_5` 480p. Wait with `jobs_wait`, fetch with `check.py fetch`.

## Phase E — Film + edit (~3 credits for music)

1. `check.py stage/film` joins the clips → plain film (episode 1: 43.1 s).
2. Editor scripts in `$HF_WORKFLOWS/short-drama/scripts/editor` (prefix:
   `cd edit && export DRAMA_SKILL_SCRIPTS=$HF_WORKFLOWS/short-drama/scripts/editor S=$DRAMA_SKILL_SCRIPTS DRAMA_ASR_LANGUAGE=tl &&`).
3. EDL = `drama-work/edl/edit.py` (copy: `template/edit_edl.example.py`): trims of air, a **white flash** into the
   time jump, name cards (Bebas Neue, yellow 255,214,64, Montserrat captions), time card "Dawn", subtitles on.
4. Fix the subtitles by hand in `drama-work/subtitles/edit.json` (Whisper mishears Tagalog: "Kenan" → "Kailan").
5. Render: `python3 $S/render.py drama-work/edl/edit.json` then `python3 $S/qc_check.py edit`.
6. **Score:** one cue for the whole film (`template/cues.example.json`): tense pulse → swell at the magic moment →
   warm resolve. `check.py music` → `estimate_audio_cost` → `check.py price … --quotes <credits> --by-ref` →
   `generate_audio_batch` by ref → `check.py sent <file> <job_id> --credits X` → fetch → copy to
   `drama-work/music/edit/m1.mp3` → `music.py takes edit` → add `music=[…]` + `music_asked` to the EDL →
   `render.py --audio-only` → `qc_check.py edit --audio-only` → `out/edit/edit_music.mp4`.
7. Upload (`media_upload` + curl PUT with `-H "If-None-Match: *"` from the sandbox + `media_confirm`),
   `show_result` (action short_drama, preset /short-drama), `register_result` (kind short_drama, run_id), then
   save `close.plain_url`, `close.edited_url`, `close.register` in plan.json and `check.py close plan.json`.

## Phase F — Voice pass (ElevenLabs) — what makes it feel real

The Higgsfield voices sound AI and mispronounce Tagalog. Replace them:

1. **Windows:** take each line's time and speaker from `drama-work/subtitles/edit.json` (`who`, `start`, `end`).
   For exact mouth timing use the word times in `drama-work/transcripts/edit/c<N>.json` (clip time → timeline time:
   timeline = segment start + (clip_time − segment in)).
2. **Dante (Chavz):** cut his lines out of the edit audio (gate to his windows), send **only the spoken parts** to
   the ElevenLabs **voice changer** (flow node `voice-changer`, model `eleven_multilingual_sts_v2`, voice Chavz) —
   it keeps timing and emotion, so it stays in sync.
3. **Heidi (Starla):** make **every line fresh with TTS** (`creative_generate_speech`, model `eleven_v4`, voice
   Starla, `generations_count: 1`) with emotion tags, e.g.
   `[panicked, out of breath] Dante! [desperate, almost crying] Tulungan mo ako... nawala 'yung buong video ko!`
4. **Sync** each new line to the mouth (`SYNC.md`): split the TTS at its pauses, put each phrase at the original
   phrase start, speed a phrase up with `atempo` (≤1.5) if it is longer than the mouth. Check with faster-whisper.
5. **Mix** (`template/revoice.py`): original sound with the old voices cut out of the line windows + rain loop under
   the night lines + new voices (loudnorm −15) + score (−26 LUFS, fades at the end) → final loudnorm −14 LUFS,
   −1.5 dBTP → mux onto `edit_music.mp4` (the picture with cards + subtitles).
6. Upload + `show_result`, Teng watches, fix any line he points at.

## Phase G — Save

`episodes/realism-NNN-<topic>/`: `EPISODE.md`, `script.txt`, `subtitles.json`, final mp4 (download through the
built-in browser if the shell can't reach the CDN), and a line in `SPRITEBRAIN.md` change log.
