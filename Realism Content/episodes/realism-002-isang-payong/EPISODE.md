# realism-002-isang-payong — "Isang Payong" (One Umbrella)

**Status:** ✅ made and approved by Teng 2026-11-27 ("Nice good its done"). Final: `realism-002-isang-payong-HQ-9x16.mp4`
(Higgsfield media `942539fb-8383-460a-9297-7ef73026c4b1`). Old copy before the pronunciation fix: `old-v1-before-basa-fix.mp4`.

## Idea
Korean-drama style romance, in Taglish. Rainy night, convenience store: Heidi has no umbrella; Dante walks up in slow
motion and shares his. Walking home he tilts the umbrella toward her and his shoulder gets soaked. "Hindi. Ikaw lang."
→ "Bakit basa 'yung balikat mo?" → "Basta ikaw, hindi nababasa." → "...Ang korni mo." → freeze frame, "Itutuloy…".

## Plan (follow `../../WORKFLOW.md`)
- ~45 s, 9:16, 480p draft, Higgsfield /short-drama, style `realism_cinematic`, Full auto.
- Cast: Dante (Teng's photo), Heidi (Heidi's photo, with her OK). Ages null unless Teng types them.
- 2 locations: convenience store front (neon, awning, rain), quiet residential street (streetlights, puddles).
  Max one clip per started 15 s → about 3 clips.
- K-drama touches: slow motion on his walk-in; umbrella tilt + wet shoulder; soft piano + strings score that swells at
  "Ikaw lang" and again at the end; freeze frame + "Itutuloy…" card; name cards Dante / Heidi.
- Voices: Dante = Chavz, Heidi = Starla (fresh TTS, every line) unless Heidi records her own. Sync by phrase (`../../SYNC.md`).
- Lighting idea: neon pink/blue from the store sign + warm streetlights, reflections in puddles, soft rain haze.
- Option: try MAGI-2 (1080p, own sound, ~25 credits / 10 s) for one scene and compare (see manga style MAGI-2 guide).

## Expected cost
~150 Higgsfield credits (pictures + 480p clips + score) + ~400 ElevenLabs credits for voices (less if Heidi records).
Ask Teng before starting.

## What was actually made (2026-11-27)
- Higgsfield /short-drama, project `isang-payong-q7m2` (sandbox `~/short-drama/isang-payong-q7m2`), ~139 Higgsfield credits.
- Revoice in sandbox `~/revoice2` with `revoice.py` + `revoice.config.json` (copy saved here). ElevenLabs flow `ecfKyEk06fR1SuN8Uq67`.
- ElevenLabs spent: ~1,170 credits on the first voice passes + ~409 on the pronunciation fixes (lots of trial; see LESSONS).

## Spellings that finally worked in ElevenLabs (eleven_v4)
| Script word | Typed as | Line |
|---|---|---|
| basâ (wet) | **ba.sah** | Heidi: `[softly, touched and concerned] Bakit ba.sah ahng balihkat moh?` |
| balikat | **balihkat** | (same line) |
| nababasâ | **naba ba.sah** | Dante: `[easy and warm, playing it down] Okay lang. Basta ikaw, hindi naba ba.sah.` |
| Saan ka | **Sa an.ka** | Dante: `[gentle and easy] Sa an.ka uuwi` |
Failed: accent marks (basâ), "bahsa", "bah-sah" alone, IPA `/bɐˈsaʔ/` (worst), multilingual_v2 "formatter" style (sounded AI).

## Final sync (every word within ~0.1 s of the mouth, checked with whisper on both tracks)
H1 "Ang malas naman" 1.93 ×1.45 · "wala akong payong" 3.60 · D1 "Sa an.ka uuwi" 5.47 · H2 6.88 / 8.04 · D2 8.9 ·
H3 17.06 / 18.42 ×1.35 · D3 20.2 · H4 24.52 ×1.1 · D4 26.56 / 27.50 ×1.4 / 28.14 ×1.3 · H5 "Ang korni mo" 32.10 ×1.15
