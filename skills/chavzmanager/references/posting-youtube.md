> **LONG-FORM @chavzai (Teng 2026-11-25, SPRITEBRAIN rule 17):** use `I:\SPRITEBRAIN\tools\yt_upload.py` (API, full HQ, schedule), not the browser. Upload + schedule WITHOUT asking: Claude picks Tue–Thu 5:00 pm Eastern, no US holidays, then sends "✅ Uploaded — safe to turn off the PC". Guide: `I:\SPRITEBRAIN\how-we-make-it\YOUTUBE-AUTO-UPLOAD.md`. The browser steps below are only a fallback.

# Posting a YouTube Short — DRAFT (not proven yet, written 2026-11-11)

⚠️ **No YouTube channel yet** (as of 2026-11-11, `social/PAGES.md`). Teng creates it himself in his Google account
(Claude never creates accounts or types passwords). Suggested: channel name **Chavz**, handle `@chavz_official`
or close, banner `I:\SPRITEBRAIN\brand\youtube-banner.png`, picture `brand\profile-picture.png`. Add the row to
`PAGES.md`.

First real post: go slowly, screenshot every step, then rewrite this file as "proven on <video>, <date>".

## Before opening YouTube
- **`NNN-HQ.mp4`** — vertical 9:16 and **3 minutes or shorter** = YouTube makes it a Short automatically. Our loops
  (≈50–60 s) qualify. (Showcase videos in 16:9 are normal videos, not Shorts.)
- Text from the **"YouTube" section of `upload-pack.md`**:
  - **Title** (max 100 characters; put the hook first). Add `#Shorts` at the end only if it fits.
  - **Description:** the caption. **Links in Shorts descriptions are not clickable** — plain text is fine; the
    clickable spot is the channel's "Links" (Teng sets that once in Customization).
  - 3 hashtags in the description (YouTube shows the first 3 above the title).
- Subtitles: upload `chavzloop-NNN.srt` (captions are burned in too, but the .srt helps search). Language: Filipino.

## Steps (YouTube Studio on the web)
1. Load the Chrome tools (same one ToolSearch as Facebook). `tabs_context_mcp {createIfEmpty:true}`.
2. Go to `https://studio.youtube.com/` → check the channel in the corner is Chavz → **Create → Upload videos**.
3. **Upload the HQ file in pieces** — as in `posting-facebook.md` step 3, then hand the File to Studio's own
   `input[type=file]` and fire `change`. YouTube takes big files fine.
4. **Details:** title, description. **Thumbnail:** Studio's web form often has no custom thumbnail for Shorts —
   if the "Upload file" option is there, use `cover.png`; if not, skip it (the cover can be picked later in the
   YouTube phone app: Short → edit → thumbnail). Write down which it was.
5. **Audience: "No, it's not made for kids".** Tags (Show more): `Claude, Claude AI, AI video, Taglish`.
   Language: Filipino. Subtitles: upload the .srt.
6. **"Altered or synthetic content": YES** (Show more / the Details step). Our voice is an AI copy of Teng's voice
   and the character is AI-made — say yes (house rule: AI label ON). Paid promotion: NO unless a real paid deal.
7. Video elements: none. Checks: wait for "No issues found" (copyright check). If it flags the music, stop and tell
   Teng.
8. Visibility: **Public** (or Schedule if Teng gave a date/time). **STOP.** Screenshot, send to Teng, list what is
   filled in. Click **Publish** only on his OK.
9. After Publish: copy the link Studio shows (`youtube.com/shorts/<id>`), open it, confirm it plays as a Short.
10. Log: `upload_report.py mark <video> YOUTUBE uploaded --link <url>`, `POSTS.md`, `upload-pack.md`; `sync.cmd`.
    Ask "Upload it to the other platforms too?".

## If something blocks
No channel, a Google sign-in or phone verification (Teng does it), a changed layout, or an upload failing twice →
stop, tell Teng, offer the phone way (YouTube app → Create → Short → upload the HQ file; Claude sends him the file,
cover and text with SendUserFile).
