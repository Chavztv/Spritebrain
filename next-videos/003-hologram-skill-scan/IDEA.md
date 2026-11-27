# 003 — "I-scan natin ang isang Claude skill"
Status: 📝 script approved (2026-11-11) — waiting for Teng to pick it for production
Type: loop
Style: hologram (Sci-fi Hologram HUD)
Source link: none (our own topic)

## Why
People hear "Claude skills" but don't know what's inside. A HUD scan shows the parts one by one, and our 3 skills
are the real example.

## Doable check ✅
- Official: a skill is a folder with a `SKILL.md`; its top has a name and a description that tells Claude when to use
  it; extra files (references, scripts) are loaded only when needed (Claude Code / Agent Skills docs).
- We have it: `C:\Users\owner\.claude\skills\chavzscript\`, `chavzvideo\`, `chavzmanager\`.
- We did it ourselves: built and merged 2026-11-11.

## Test plan
1. Open `chavzvideo\SKILL.md` and show the name + description at the top (screenshot).
2. Show the `references\` and `scripts\` folders (screenshot).
3. In a session, say "gawa ka ng script" → Claude picks `chavzscript` by itself (screenshot of it loading).
Save in `proof\`.

## Notes
Cost: voice ≈ 830 credits. The HUD shows the real folder tree, redrawn (no screenshots in the film).
