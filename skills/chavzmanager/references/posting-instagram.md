# Posting a Reel on Instagram `chavz.ai` (was tobiasadam28; chavz_official is locked/unused since 2026-11-22) (proven on chavzloop-001, 2026-11-11)

Claude in Chrome does it; Teng only says "share". He must be logged in to **instagram.com as `chavz.ai`**
(Creator account linked to the Chavz Facebook Page). Never type the password.
⚠️ Chrome may be on another IG account (on 2026-11-11 it was `tobiasadam28`) — **check the name top-right on
instagram.com first**; if it's wrong, stop and ask Teng to Switch himself.

## Before opening Instagram
- **`NNN-HQ.mp4`** (never a small copy), `cover.png` (1080×1920), caption from the **"Instagram" section of
  `upload-pack.md`** (make it if missing).
- Caption rules: links aren't clickable → plain text (`claude.ai/download`), no comment bait; **max 5 hashtags**;
  strong first line (~125 chars show before "more"); max 2,200 chars; keep the AI note.
- Split the file into the scratchpad: `split -b 9000000 -d NNN-HQ.mp4 <scratchpad>/igNNN/hqpart_` and note
  `sha256sum` + size. (Scratchpad paths work with `file_upload`.)

## Steps
1. Load the Chrome tools in one ToolSearch (tabs_context, navigate, computer, find, file_upload, javascript_tool,
   browser_batch, tabs_close). `tabs_context_mcp {createIfEmpty:true}`; use that tab id (ids die between turns).
2. `https://www.instagram.com/` → zoom on the top-right account name = `chavz.ai`.
3. Left bar **Create (+)** → **Post** → "Create new post" dialog opens (it has one `input[type=file]`,
   accept includes video/mp4).
4. **HQ file in pieces:** JS adds `<input type=file id=claude_chunks aria-label="claude chunk input">` (fixed, top
   left, high z-index) with a `change` listener pushing files into `window.__parts`; `find` its ref; `file_upload`
   each piece in its **own** call, in order. JS: de-duplicate by name, sort, `new File(parts,'NNN-HQ.mp4',
   {type:'video/mp4'})`, compare size + SHA-256 to the local file (return only "MATCH"/"MISMATCH" — a raw hash gets
   blocked in the output). Then put it on Instagram's input with a `DataTransfer`, dispatch bubbling `change`,
   remove the helper input.
5. A notice "Video posts are now shared as reels" → **OK**.
6. **Crop:** `find` "Select crop" and click it **by ref** (the window can resize after the upload, and a click by
   coordinates outside the dialog opens "Discard post?" — then click Cancel) → **Original** (default was 1:1 —
   never post square). → **Next**. (Also proven on chavzloop-002.)
7. **Edit step:** "Cover photo" → don't click "Select from computer"; `find` the hidden file input
   (accept image/jpeg,image/png) and `file_upload` `cover.png`. The preview shows the cover. (Screenshots can time
   out for ~30 s right after — just retake.) → **Next**.
8. **New reel step:** click "Add a caption…", type the caption (newlines work). ⚠️ **Never press Escape** — it
   opens "Discard post?"; if it appears, click **Cancel**. Check the text with JS (`[role=dialog]
   [contenteditable=true]`.innerText).
9. **Add AI label: ON** (switch is right there on the form). Advanced settings: hide like counts OFF, turn off
   commenting OFF. Since 2026-11-23 the form shows **"Share to" a Facebook profile (Toti San)** — keep it OFF (FB is posted on the Chavz page separately; proven on chavzloop-003).
10. **STOP.** Screenshot, SendUserFile it to Teng, table of what's set. Click **Share** (top right) only on his OK.
11. "Sharing" spinner takes ~45 s for 79 MB → "Your reel has been shared." → Done.
12. Open `https://www.instagram.com/chavz.ai/reels/`, JS `a[href*="/reel/"]` → the new id. Log as
    `https://www.instagram.com/reel/<id>/`.
13. `upload_report.py mark <video> INSTAGRAM uploaded --link <url>`, `social/POSTS.md` row, upload-pack status line,
    delete the scratchpad pieces, close the tab, `sync.cmd` (or robocopy the skill + git commit). Ask "Upload it to
    the other platforms too?".

## Other way: Meta Business Suite
`https://business.facebook.com/latest/reels_composer` can post to IG (tick only Instagram if FB already has it).
Not tried yet.

## If something blocks
Wrong account, a changed layout, or an upload failing twice → stop, tell Teng, offer the phone way (SendUserFile the
HQ file, cover and caption to him; he posts in the app and gives the link to `mark`).
