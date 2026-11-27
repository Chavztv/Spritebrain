# Realism Content — RULES (strict)

1. **Real people only with consent.** Teng (Dante) and his wife Heidi agreed to be in these videos. Anyone else's
   face needs that person's OK first. Photos are uploaded by Teng himself with Higgsfield's upload widget
   (`media_upload_widget`) — never copy a photo from another site/CDN into Higgsfield ourselves (that was refused once).
2. **Voices (fixed):**
   - **Dante → his ElevenLabs voice "Chavz"** (`xQBcWvYBG6iJ8RZdy3Jj`), 1 take.
   - **Heidi → ElevenLabs stock voice "Starla – Casual Filipino Conversationalist"** (`nAjIdBO5jCaTG1W0RTrz`),
     **every one of her lines**, made fresh with TTS (eleven_v4 + emotion tags), 1 take per line.
   - **Never use Heidi's cloned voice ("Heidi Lyn") unless Teng asks.** When Heidi records her own lines, use her
     real recording instead of Starla (free, best).
   - The raw Higgsfield video voices are only a timing guide — they always get replaced (they sound AI and
     mispronounce Tagalog, e.g. "Bukas" came out "Bagus").
3. **Sync is a must.** Every new line is lined up with the mouth on screen, phrase by phrase (`SYNC.md`). Check with
   word timestamps (faster-whisper) against the original before showing Teng.
4. **Money: flag before spending.** Say the price (Higgsfield credits / ElevenLabs credits) before any paid step and
   wait for the OK, except steps inside a plan Teng already approved. Higgsfield /short-drama has a hard cap
   (`plan_total`); never go over it. Send ElevenLabs only the spoken parts, never full tracks with silence (you pay for silence).
5. **Unlimited plans don't work through the connectors.** Magnific/Higgsfield "unlimited" only counts on their
   websites; through Claude every generation costs credits.
6. **Format:** 9:16 vertical, 480p draft unless Teng asks for higher, ~40 s, 3 scenes, Taglish (Tagalog lines,
   English words where natural). Name cards for each character the first time they appear, a time card on time jumps
   ("Dawn"), burned subtitles, one score cue.
7. **No music inside the generated clips** (prompt restriction) — the score is added in the edit, so it can be
   levelled under the voices.
8. **Characters never stare at the camera** except a deliberate final look into the lens. (Teng found the constant
   camera stare weird.)
9. **I can't hear or watch** — but I CAN measure: check sync word by word myself (SYNC.md strict rule) and use the
   Magnific `video_analyze` listening check; report what was measured, then ask Teng to watch.
10. **Save every episode** in `episodes/realism-NNN-<topic>/` with `EPISODE.md`, script, subtitles and the final
    video, and update `SPRITEBRAIN.md` change log (SPRITEBRAIN rule 1).
11. **Sync is checked by me BEFORE showing** — every word of every line within ~0.1 s of the mouth, whisper on both
    the original and new voice tracks (`SYNC.md`). Teng should never have to point out a sync problem.
12. **Tagalog words ElevenLabs says wrong → fix the spelling** (`ba.sah`, `Sa an.ka`, `balihkat`; see `VOICES.md`),
    one take, let Teng listen before it goes in.
