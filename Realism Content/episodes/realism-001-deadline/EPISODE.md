# realism-001-deadline — "Deadline"

**Status:** ✅ approved by Teng 2026-11-26 ("Perfect!"). Not posted yet.
**Final video:** `realism-001-deadline-HQ-9x16.mp4` (this folder) · online:
https://d2ol7oe51mr4n9.cloudfront.net/user_37hBVSO3Jh5oiXaNSUdoWjS5xgb/c557ff7a-ca0c-4ed2-a426-2c761dc145f6.mp4
(Higgsfield media `c557ff7a-ca0c-4ed2-a426-2c761dc145f6`)

## Story
Rainy night. Heidi bursts into Dante's editing room — her whole video is lost, deadline is tomorrow morning. Dante
taps one key: his "secret weapon" (glowing timelines, storyboards, voice waves) fills the room. Night races by.
Dawn: her video is done. "Paano mo… nagawa 'to?" — Dante, into the lens: "Walang imposible… basta may AI."

## Specs
- 9:16, 480p draft, 39.6 s, 7 segments, 24 shots, −14 LUFS.
- Higgsfield /short-drama, style `realism_cinematic`, Full auto, run `short_drama-7XCzEJtN3dALrs6t-u_K8-fEGB3nXJUCA`,
  sandbox folder `~/short-drama/deadline-dc7q/` (sandbox files expire after 24 h idle — this folder is the backup).
- Cast: Dante = Teng's photo (media `677be967-09d0-44a0-a866-0596c74c369a`, sheet `be3e10c3-…`),
  Heidi = Heidi's photo with her OK (media `dd60b676-5765-4264-971c-1ebb2785a729`, sheet `534bd20b-…`). Ages left null.
- Clips (seedance_2_5, 480p): n1 street 5 s, n2 room 27 s, n3 dawn 11 s.
- Edit: tight cut, white flash into dawn, name cards Dante / Heidi (Bebas Neue yellow), time card "Dawn",
  13 burned subtitle lines, one score cue (m1, elevenlabs_music_v2, 42 s).
- Voices: Dante = Chavz (voice changer, flow node), Heidi = Starla, all 4 of her lines fresh TTS (eleven_v4),
  synced by phrase (`../../SYNC.md`). ElevenLabs flow `U4emRQldVqxC3ZZ3IPlT`.
- Mix: `revoice.config.json` + `../../template/revoice.py` (rebuilds the final exactly, tested).

## Versions on the way (all on Higgsfield media)
| Version | media id | Note |
|---|---|---|
| Plain film | d903ab9b-e079-4fa9-81ed-8cfe43ee6e5e | 43 s, no edit |
| Edit + score | cf63407d-4b00-4aab-86a0-1b7b9bbd06fa | original AI voices ("Bagus" problem) |
| Heidi Lyn + Chavz | 822a3cc3-5918-4d0b-abb4-e7381a935e10 | voice changer only — rejected (unnatural, clone not wanted) |
| Starla (STS + 2 TTS) | 1fa934d4-4154-4e9a-a997-89fffe0df39f | mixed |
| Starla all TTS | 359bce25-226b-4f48-9cbb-f7220bfe9ef6 | line 1 out of sync |
| **Final, synced** | **c557ff7a-ca0c-4ed2-a426-2c761dc145f6** | ✅ approved |

## Cost
~149.6 Higgsfield credits + ~1,790 ElevenLabs credits (much of it learning; see `../../COSTS.md`).
