# Chavz Video Gallery (Teng's phone review page)

Link: https://claude.ai/artifact/DRQr8wfkzn15fzadCVL7BS (private, Teng only). Rebuilt 2026-11-12 (Teng picked
"A Review Inbox + full-screen player + Chavz Studio tab"). Page source: in this session's scratchpad at the time;
read the live page with `Artifact read` before changing it.

Tabs: **Inbox** (review new/fix) · **Ready** (lineup, approved, not posted anywhere) · **Posted** (lineup, posted on
1+ platform) · **Trials** (group trial, plus "Older videos") · **Chavz Studio** (next video, lineup, waiting, posted).
Tap a thumbnail → full-screen player with Approve / Fix (note) / Fav / Save.

## Add every finished HQ (do it right after the HQ is made, no need to ask)
1. Phone copy ≤ 20 MiB (asset limit): 9:16 → `scale=720:-2`, 16:9 → `scale=1280:-2`, H.264 ~2.4 Mbps (lower for
   long videos), AAC 128k, `+faststart`. Poster: one jpg at ~30 % of the video, `scale=480:-2` — REQUIRED: the page shows only pictures (video previews swallowed taps on phones, 2026-11-13). Never touch the HQ.
2. Upload both: `Artifact` publish, `url` above, `asset: true`, `file_paths: [mp4, jpg]` → ids.
3. `ArtifactData set videos/<project or trial id>`:
   `{title, group: "lineup"|"trial", style, seconds, shape: "tall"|"wide", assetId, posterId, addedAt (ISO UTC),
   favorite: false, review: "new", file: "<path of the real HQ under I:\SPRITEBRAIN>"}`
   Lineup videos also get `platforms: {FB:"", IG:"", TT:"", YT:""}` (fill each with the post link once posted).
4. Tell Teng: "It's in your Inbox" + the link.

## Read Teng's answers (start of every video session)
`ArtifactData query videos where review == "fix"` → his `note` is a fix request: do it, re-render, replace the
asset (upload new, update `assetId`/`posterId`, set `review: "new"`, delete the old asset). `review == "approved"`
= his OK for that video (still ask before posting anything).

## Keep Chavz Studio current
When LINEUP.md changes, `ArtifactData set studio/board` = `{next:{num,title,style,status}, lineup:[{num,title,style,status}], updatedAt}`.
When a video is posted, update its `platforms` links (chavzmanager).

## Scripts (added 2026-11-13)
- Studio lineup rows carry `script` (plain text from SCRIPT.md: tables turned into "N. spoken line" + "📺 on screen"); tapping a row opens it. Re-run the conversion when a script changes.
- A video doc may carry `script` too (trials have it): the player shows a 📝 Script button.
- The player plays through the tab it was opened from: ▲ Previous / Next ▼ buttons, swipe up/down, arrow keys.

## Daily auto-check (2026-11-13)
Scheduled task `chavz-gallery-autocheck` (every day 09:03, while the PC and the Claude app are on; a missed run starts at the next launch).
It adds new HQ files (Trial HQ + projects/*-HQ.mp4), copies post links from FOR UPLOAD/*/status.json, refreshes
studio/board with `I:\SPRITEBRAIN\tools\gallery_studio.py`, and lists Teng's Fix notes. It never posts, renders or pays.

## Reject (2026-11-13)
Red ✗ on each card → asks "Yes, reject / Keep it" (two taps, Teng's rule). Sets `review: "rejected"`; the video leaves
Inbox/Ready/Posted/Trials and shows under Trials → Rejected with ↩ Restore (back to `review: "new"`). Nothing is deleted.
Treat rejected as dropped: no fixes, no posting, not added to the lineup. Never delete its files without asking Teng.
Undo of an approval also needs two taps within 4 s.
