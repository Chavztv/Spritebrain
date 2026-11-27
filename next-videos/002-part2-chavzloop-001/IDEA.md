# 002 — Part 2 of chavzloop-001: "Iisang utak"
Status: ✔️ done — approved by Teng 2026-11-11 → projects/chavzloop-002-screencast/
Type: loop
Style: screencast (Living Screencast — same template as 001)
Source link: none (our own topic)

## Why
001 ends with "Follow para sa Part 2" on screen. Part 1 showed how Claude makes the reels; Part 2 shows why every
reel comes out the same: one folder (SPRITEBRAIN) with the character, voice, rules and every finished video, and a
CLAUDE.md that Claude reads when it opens in that folder.

## Doable check ✅
- Official: Claude Code reads a `CLAUDE.md` in the folder it is opened in (Claude Code docs, "memory" / CLAUDE.md).
- We have it: `I:\SPRITEBRAIN\` with `CLAUDE.md` + `SPRITEBRAIN.md`; `sync.cmd` saves everything with one double-click.
- We did it ourselves: built 2026-11-11; lessons are added to the change log after each video.

## Test plan (run before any paid step)
1. Open a new Claude Code session in `I:\SPRITEBRAIN\` and ask "what are our video rules?" → it answers from
   SPRITEBRAIN.md without being told (screenshot).
2. Double-click `sync.cmd` → "Saved snapshot." (screenshot).
3. Show the change log with a lesson added after a video (screenshot).
Save the screenshots in `proof\`.

Results 2026-11-11: test 2 ✅ (proof/test2-sync.txt) · test 3 ✅ (proof/test3-changelog.txt) · test 1 ⏳ needs a new session opened in I:\SPRITEBRAIN (Teng).

## Notes
- Cost: voice ≈ 830 ElevenLabs credits for ~57 s. No new poses needed.
- Promises "Part 3" on screen — only keep that line if Teng wants a Part 3 (could be 003 below).

## Test results
- 2026-11-11 test 2 (sync.cmd) ✅ — proof/test2-sync.txt
- 2026-11-11 test 3 (change log) ✅ — proof/test3-changelog.txt
- 2026-11-11 test 1 (new session in I:\SPRITEBRAIN reads the rules) ✅ — proof/test1-new-session.txt
