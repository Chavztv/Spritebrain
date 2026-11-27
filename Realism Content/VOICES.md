# Realism Content — voices

| Character | Voice | ID | How |
|---|---|---|---|
| Dante (Teng) | **Chavz** (Teng's own ElevenLabs voice) | `xQBcWvYBG6iJ8RZdy3Jj` | Voice changer (speech-to-speech) on the clip's own line, so lips stay in sync. Or TTS if a line must be re-said. 1 take. |
| Heidi | **Starla – Casual Filipino Conversationalist** (stock, ElevenLabs library) | `nAjIdBO5jCaTG1W0RTrz` | Fresh TTS for **every** line, model `eleven_v4`, emotion tags, `generations_count: 1`. Then synced (`SYNC.md`). |
| Heidi (later) | Heidi's own recording | — | When she records, use it directly (free, most real). Fit to mouth the same way. |
| — | "Heidi Lyn" (clone of Heidi, fil) | `63HJreohaNJ2IBMMHRpA` | **Do not use** unless Teng asks. |

Other Filipino stock voices found (backup choices): Camille `BtcCEANLn920ZIoN9grW`, Nene `6LW3c1KIrbSiLq6DZ0tr`,
Cielle `6LXO12QQcaZd6xGp9UIZ`, Ate Weng `OPouXJLzlYeaXfgM6Q7O`.

## Tags that worked (eleven_v4)

- `[panicked, out of breath] Dante! [desperate, almost crying] Tulungan mo ako... nawala 'yung buong video ko!`
- `[quietly, voice breaking, about to cry] Bukas ng umaga.`
- `[whispering, amazed] Ano 'yan...?`
- `[just woke up, soft and amazed] Paano mo... nagawa 'to?`

## ElevenLabs flow used

Flow "Deadline revoice" `U4emRQldVqxC3ZZ3IPlT`. Voice changer node = `voice-changer` / `eleven_multilingual_sts_v2`
with `model_parameters.voice_id`. Audio goes in with `creative_attach_reference_file` (a public https URL — upload the
clip to Higgsfield media first and use its cloudfront URL). Results are downloaded in the Higgsfield sandbox with curl.

## Tagalog pronunciation in ElevenLabs (eleven_v4) — spellings that work
ElevenLabs reads Tagalog with English rules (no language setting in the connector), so heteronyms come out wrong
(basâ "wet" → bása "read"). Fix by SPELLING, one take at a time, and let Teng listen before using it:
- **dot splits a syllable**: `ba.sah` = basâ, `naba ba.sah` = nababasâ, `Sa an.ka` = Saan ka
- **h after a vowel** to stop the English sound: `balihkat`, `ahng`, `moh`
Failed: accent marks, `bahsa`, IPA in slashes (worst), multilingual_v2 formatter style.
If spelling still fails: Teng records the line on his phone → voice changer to Starla/Chavz.
