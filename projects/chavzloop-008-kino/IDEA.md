# 008 — "Wala akong editing app" (the edit is code)
Status: 📝 script approved (Teng 2026-11-19)
Type: loop
Style: `kino-montage`. Alternates: `screencast` (plain screen look), `caption` (news style)
Source link: none — suggested by Claude from the trending check (2026-11-19)

## Why
"Make videos with Claude Code" is one of the biggest Claude topics this month: several YouTube tutorials
(Nov 3–16) and X posts about making viral reels with Claude. Teng is real proof of it. Different from 001
(001 = setup steps; 008 = how editing works without an editing app: talk → code → still → render).

## Sources (for us only, never in the script or caption)
- X: theoxmotion "viral videos with Claude Code for $0" (Nov 1) — https://x.com/theoxmotion/status/2116684286837330374
- X: aribk24, Claude skill video format — https://x.com/aribk24/status/2120136206784557366
- YouTube: https://www.youtube.com/watch?v=kDcxEIDC5NA · https://www.youtube.com/watch?v=rgYWraz5RhE · https://www.youtube.com/watch?v=IoZ5aRUCbyI
- We do NOT repeat their "$0" claim: our voice uses ElevenLabs credits.

## Doable check ✅
Every claim is our own working pipeline (SPRITEBRAIN rules + chavzvideo):
- No Premiere/CapCut: our reels are built in code (Lemo-Opuscar films + our tools), rendered with ffmpeg.
- Lip-sync per word, word captions, cuts on the beat: `tools/taglish_lipsync.py`, word-highlight captions, beat grid in the film code.
- Change by talking → still first → render only on OK: rule 9.
- Same script, other style: the Mahal trial exists in boxpink, boxviolet and kino-red (`trial-version/Trial HQ/`).
- Loop, last frame = first: `tools/loopcheck.py`.

## Test plan (run before any paid step)
1. Open the edit file of 002 (`projects/chavzloop-002-screencast/film/`) → screenshot of the code (for line 3–4).
2. In a session, ask "palakihin mo si Chavz sa scene 2" → Claude edits the code and sends a still → screenshot of
   the request + the still (lines 5–6).
3. Confirm no editing app is installed/used for 001/002 (only code + ffmpeg) → note it here.
4. Screenshot the Mahal trial in two styles side by side (line 8).
5. Run `loopcheck.py` on 002 HQ → screenshot of the pass (line 9).
Save all screenshots in `proof\`. These screenshots are also the film's "evidence" windows.

## Notes
- Cost: voice ≈ 780 ElevenLabs credits for ~50 s. No new poses (point, thumbs, cheer exist).
- Voice text: no digits. "CapCut", "Premiere" said as English.
- On-screen only: "Follow para sa Part 2".

## Test results (2026-11-19) — ALL PASS ✅
Proof in `proof\`:
1. `1-code-002-film.png` — the real edit file of 002 (film.js lines 140–162): every beat is a line of code. PASS
2. "Palakihin mo siya" — on a copy of 002, one line changed (`2-edit-diff.txt`: `px: 8` on the scene-3 stand),
   still rendered in ~0.3 s: `2-still-before.jpg`, `2-still-after.jpg`, side by side `2-before-after.jpg`.
   Original 002 untouched. PASS (the bigger Chavz pokes above the window — a real "fix the still" moment for line 7).
3. `3-no-editing-app.txt` — 002 is built only by build.sh (node render + python mix + ffmpeg). PASS
4. `4-mahal-two-styles.jpg` — same Mahal script, same moment, boxpink vs kino-red. PASS
   ⚠️ those old trial frames show "FILM · OPEN DOOR · USA" tags — crop them out if used (rule 14).
5. `5-loopcheck-002-HQ.txt` — LOOP PASS, first vs last frame diff 0.51/255. PASS
The script may now say "tinest namin". kino-red trial = a working kino-montage build to start from.
