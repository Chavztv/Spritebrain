# Realism Content — real-people cinematic short drama

**What it is:** a short, live-action-looking drama reel (9:16, ~40 s) starring **real people from real photos**
(Teng/Dante and Heidi), made on **Higgsfield /short-drama**, with Tagalog dialogue, name cards, burned-in
subtitles, a music score and **fixed voices from ElevenLabs** (Chavz for Dante, Starla for Heidi).

It is a **separate content type** from the sprite/Lemo/manga styles: no sprite, no cartoon — it should look like a
real film scene. First episode: **`realism-001-deadline`** ("Deadline"), approved by Teng 2026-11-26 ("Perfect!").

## Read in this order

| File | What it tells you |
|---|---|
| `RULES.md` | The strict rules for this content (voices, consent, money, sync). Read first. |
| `WORKFLOW.md` | The full step-by-step recipe, from idea to the final synced video. |
| `SCRIPT-TEMPLATE.md` | How to write the script (length, scenes, lines, Taglish tips) + a blank template. |
| `PROMPT-RECIPE.md` | The exact prompt blocks that gave the realism look (lighting, lens, restrictions, shot list). |
| `VOICES.md` | Voice IDs and how each character's voice is made. |
| `SYNC.md` | How to make a new voice line match the mouth on screen (the method that fixed "Dante! Tulungan…"). |
| `COSTS.md` | What episode 1 really cost, and how to spend less next time. |
| `LESSONS.md` | Every mistake we hit and its fix — don't repeat them. |
| `template/` | Reusable code: `build_prompts.py` (clip prompts), `edit_edl.example.py` (the cut, cards, music), `cues.example.json` (score), `revoice.py` (voice swap + sync + mix). |
| `episodes/<name>/` | One folder per episode: `EPISODE.md` (all IDs, links, timings), script, subtitles, final video. |

## Name for videos

`realism-<NNN>-<topic>` → e.g. `realism-001-deadline`, `realism-002-<topic>`.

## The look in one line

Realism cinematic (Higgsfield style `realism_cinematic`), real skin, light only from named sources in the room,
rule-of-thirds framing, light anamorphic lens, fine 35mm grain, 9:16, Taglish dialogue, yellow Bebas Neue name
cards, Montserrat subtitles, one music cue under the whole film.
