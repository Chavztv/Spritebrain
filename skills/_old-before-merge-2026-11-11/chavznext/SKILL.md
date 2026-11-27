---
name: chavznext
description: Teng's video lineup in I:\SPRITEBRAIN. Shows the list of upcoming Chavz videos so Teng can pick the next one, adds new ideas, starts the picked video with the right skill, and moves finished videos to Done. Use whenever the user says /chavznext, "chavznext", "ano next video", "do we have a lineup", "lineup", "next video", "what's next", "add this to the lineup", or sends a link/idea "for later", even if they do not name the skill.
---

# chavznext — the lineup

The lineup lives in `I:\SPRITEBRAIN\next-videos\LINEUP.md`, one folder per idea: `next-videos/NNN-<name>/IDEA.md`.
Read `I:\SPRITEBRAIN\SPRITEBRAIN.md` first (standing rules). Teng is not a developer: short, plain English/Taglish.

**Teng decides.** Never start making, voicing or paying for a video until he picks it.

## 1. "Ano next video?" / "lineup?" → show the list
Read LINEUP.md and each 💡/✅ idea's IDEA.md. Show a short table: number, title, type, style (if chosen), status,
one line on why it's good now (e.g. "001 promised Part 2"). Then ask which one to make (AskUserQuestion with the
ideas as options + "none yet"). If the lineup is empty, say so and offer 2–3 ideas (marked "suggested by Claude").

## 2. Add an idea
Teng gives a topic, a link, or says "add this". Make the folder and IDEA.md from the template below and add a row
(status 💡). Number = next free number across lineup + done (never reuse). Don't download/transcribe yet unless he
asks — just save the link. Confirm in one line.

IDEA.md template:
```
# NNN — <title>
Status: 💡 idea — waiting for Teng
Type: chavzloop | chavz-reel | chavz-showcase
Style: <short name from lemo/STYLE-SHORT-NAMES.md, or "pick from script">
Source link: <url or none>
## Why
## Topic options / hook
## Notes (cost estimate, poses needed, deadline)
```

## 3. Teng picks one → start it
1. Status → 🎬 in production, date.
2. Hand off to the right skill with the IDEA.md as the brief: loop reel → `chavzloop`, 30 s reel → `chavz-reel`,
   longer → `chavz-showcase`. Every Lemo style replaces its character with our sprite
   (`I:\SPRITEBRAIN\lemo\LEMO-CHARACTER-RULE.md`).
3. Naming: once the style is chosen, the video is **`<skill>-<NNN>-<short>`** (e.g. `chavzloop-002-pixel`), short
   name from `I:\SPRITEBRAIN\lemo\STYLE-SHORT-NAMES.md` (add a row if the style is new). chavzloop working folder:
   `F:\dante\CLAUDE\chavzloop\NNN-<short>\` — `sync.cmd` then files it as `projects\chavzloop-NNN-<short>\`.

## 4. Video approved → move to Done
Row → Done table with date and `projects/<name>/`; delete nothing from the idea folder (keep it as history) but set
its status ✔️. Run `I:\SPRITEBRAIN\sync.cmd`, update SPRITEBRAIN.md projects log + change log, "Used so far" in
STYLE-SHORT-NAMES.md, and commit. Then (per Teng's order) ask if everything is done, and offer the Facebook upload
pack (caption, hashtags, cover). Posting, the calendar and the numbers belong to the `chavzsocialmediamanager` skill — never post without Teng's go.

## Also
- Teng drops an idea → remove the row only on his OK (keep the folder, status ❌ dropped).
- After any change to the lineup: `git -C I:/SPRITEBRAIN add -A` and commit.

- Scripts for lineup ideas are written with the `chavzscript` skill (scripts only, nothing paid). When Teng picks a video that already has an approved `SCRIPT.md`, hand that script to the video skill and skip its script step.
