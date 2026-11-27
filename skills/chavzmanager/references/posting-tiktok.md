# Posting on TikTok @chavz.ai — PROVEN on 001/002/008, 2026-11-22

Teng signs in himself in the Claude Chrome tab group. Account: **@chavz.ai** (name Chavz).

1. `https://www.tiktok.com/tiktokstudio/upload` (wait ~10 s).
2. HQ in pieces (as posting-facebook.md step 3): helper `<input id=claude_chunks>` → `file_upload` each 9 MB piece in its OWN call →
   JS joins, checks size + SHA-256, puts the File on the page's `input[type=file][accept*=video]`, fires `change`. Shows "Uploaded … 1080P".
3. Close the "New editing features" pop-up (button "Got it").
4. Description: click the box, Ctrl+A, Delete, type the caption (links as plain text, AI note, 5 hashtags, trailing space).
5. Cover: "Edit cover" → hidden `input[type=file]` labelled "Upload cover" → `file_upload` cover-F.png → **Save** (top right).
6. Settings: Now · Everyone · High-quality ON (default). **Show more → AI-generated content ON** (first time a "Labeling AI-generated
   content" box → **Turn on**). Disclose post content OFF.
7. Wait for both checks "No issues found" → **Post** (bottom). Page jumps to Studio → Posts.
8. New post may show "Content under review" + "Only me" for a minute, then "Everyone". Link: first `a[href*="/video/"]` on
   tiktokstudio/content (reload if not there yet).
9. `upload_report.py mark <video> TIKTOK uploaded --link <url>`, POSTS.md row, sync.

Delete many old posts: tiktokstudio/content → row "⋯" (last `[data-tt=components_ActionCell_Clickable]` of a row) → Delete → modal
"Delete post?" → the Delete button just before Cancel.
