---
name: chavzscript
description: Writes fresh Chavz scripts ONLY — no voice, no video, nothing paid. From a topic, an idea, a video link, or nothing (then it suggests topics), it writes an original Taglish script for a loop reel, a 30-second reel or a showcase, fitted to a Lemo-Opuscar style if one is given, using Teng's order (English draft → humanizer → Taglish → final check → social hook + loop rule), and saves it to the SPRITEBRAIN lineup. Also does batches (e.g. one script per style). Use whenever the user says /chavzscript, "chavzscript", "write me a script", "gawa ka ng script", "fresh script", "script lang", "script for <topic>", or asks for scripts for the lineup, even if they do not name the skill.
---

# chavzscript — scripts only

Read `I:\SPRITEBRAIN\SPRITEBRAIN.md` first (standing rules). This skill **stops at the script**: no ElevenLabs, no
Magnific, no render, no posting. Making the video is `chavzloop` / `chavz-reel` / `chavz-showcase`, picked later
from the lineup with `chavznext`. Teng is not a developer: plain, short English or Taglish.

## Inputs (all optional)
`/chavzscript [topic | idea | link] [type] [style short word]`
- **type:** `loop` (default, ~50–57 s, chavzloop) · `reel` (30 s, chavz-reel) · `showcase` (45–90 s).
- **style:** a short word from `I:\SPRITEBRAIN\lemo\STYLE-SHORT-NAMES.md` (e.g. `pixel`, `chalk`, `hologram`).
  No style given → recommend the best one + two alternates from the content (one line each) and use the first
  unless Teng says otherwise. Word not in the list → show the closest matches and ask.
- **nothing at all** → suggest 3 fresh topics (Claude AI automation, video editing, useful creator tips), each with
  a one-line hook, and ask which one.
- **batch** ("5 scripts", "one per style", "the 66") → see Batches below. Ask before starting a big batch (memory:
  ask-before-queued-work).

## Research (free only)
- **Link:** download and transcribe it fully (chavzloop step 1: `yt-dlp` + `C:\Users\owner\.claude\skills\chavzloop\scripts\transcribe.py`),
  break it down with `chavzloop\references\edit-anatomy.md`. Take the IDEA only — never its words or footage.
- **Topic:** check what's true and current (web search; `agent-reach` for YouTube subtitles, Reddit, X). Facts you
  can't confirm become "hindi pa na-test" / "baka" in the script, or get cut. Never invent features, prices or numbers.
- Note the sources in IDEA.md (for us), never in the script or caption.

## The writing order (Teng's rule — always this order)
1. **English draft** — beat by beat, about 2.5–3 words per second (loop ~140 words for ~50 s; reel ~75 words for
   30 s; showcase ~110–220 words). One idea per line.
2. **`humanizer` skill** on the English: strip AI tells (not-X-but-Y, one-line closers, forced threes, hype words,
   staged openers, filler, inflated claims).
3. **Translate to Taglish** the way Teng talks: casual, short lines, English tech words kept, Tagalog for the
   feeling and the glue. Not formal Tagalog. Numbers spelled out for the voice ("sixty-six"); names spelled the way
   they sound ("Lemo Opuscar").
4. **Quick final check** on the Taglish with the same humanizer patterns — translation adds stiff or formal lines back.
5. **Hook + loop:** pick the opening from the `social` skill's hook library (`references/short-form-video.md`:
   curiosity / value / story / contrarian / contrast). For `loop`: the last line must run straight back into the
   first line (001: ends "…kasi—", opens "Lahat ng reel ko, gawa ni Claude"). For `reel` / `showcase`: end on a
   clear payoff.

## Fit the style
Read the style's `C:\Users\owner\lemo-opuscar\styles\<folder>\STYLE.md` (and `style.json` "line" / "uses"). Shape the
script to the style's story grammar — pixel = a quest with levels and a boss; chalk / whiteboard = a lesson;
newsreel / caption = news; hologram = a scan with specs; crayon = a kids' story; teardown = taking a thing apart.
Our sprite is always the character (`I:\SPRITEBRAIN\lemo\LEMO-CHARACTER-RULE.md`), so write moments for him: where
he points, cheers, does "shh", jumps.

## House rules
Original words only · never credit, tag or name a source link's owner · **no spoken call to action, no comment
bait** ("Follow para sa Part N" may be on-screen text only) · honest, no hype, no income promises · Claude and other
products named plainly, no claims they haven't made.

## Save it
1. Number = next free number across `I:\SPRITEBRAIN\next-videos\LINEUP.md` (lineup + done), never reused.
2. Folder `I:\SPRITEBRAIN\next-videos\NNN-<short or "new">-<slug>\` with:
   - `SCRIPT.md` — format of `I:\SPRITEBRAIN\projects\chavzloop-001-screencast\SCRIPT.md`: title, status
     `DRAFT — waiting for Teng's approval`, a table of spoken line + on-screen title (key word marked), the loop
     note, word count → length, the style and where the sprite acts.
   - `IDEA.md` — the `chavznext` template (type, style, source link or none, why, sources, notes, cost estimate:
     voice ≈ 830 ElevenLabs credits for ~57 s).
3. Add a row to LINEUP.md with status **📝 script ready**.
4. Show Teng the full script in chat (and the style + why) and ask: approve, change lines, or drop. On approval set
   `SCRIPT.md` status to `APPROVED by Teng <date>`. Run `I:\SPRITEBRAIN\sync.cmd`.

## Batches
Plan all topics first in one table (number, style, topic, hook) so no two repeat, show it, then write in groups of
about 10, saving each script as it is finished (so nothing is lost if the session stops). After each group, a
one-line progress note. The 66-style assignment (`I:\SPRITEBRAIN\next-videos\NEXT-ASSIGNMENT.md`): one script per
Lemo style, topics about Claude AI automation, video editing and useful related things, each fitted to its style.

## Related
`chavznext` (lineup) · `chavzloop`, `chavz-reel`, `chavz-showcase` (make the video) · `humanizer` · `social`.
