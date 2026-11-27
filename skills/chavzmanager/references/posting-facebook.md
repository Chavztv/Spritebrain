# Posting a Reel on the Chavz Facebook page (proven on chavzloop-001, 2026-11-11)

Claude in Chrome does all of it; Teng only says "post". He must be logged in to Facebook **as Chavz**
("What's on your mind, Chavz?"). Page: `https://www.facebook.com/chavzai` (the 54K Chavz page, id 61556612072712; the old 61596163295591 page was deleted 2026-11-19)
(Reels tab: add `&sk=reels_tab`).

## Before opening Facebook
- File to post: **`NNN-HQ.mp4`** (the ~12 Mbps master from `film/tools/fbmaster.sh`). Never a small copy — the
  1.2 Mbps upload of 001 looked like 480p and had to be deleted and reposted.
- `cover.png` (1080×1920) and the caption from `upload-pack.md`. Caption rules: no source-owner credit, no comment
  bait, honest AI note, at most the links Facebook allows (the form shows "2 links left").

## Steps
1. Load the Chrome tools in one ToolSearch (tabs_context, navigate, computer, find, file_upload, javascript_tool,
   browser_batch). `tabs_context_mcp {createIfEmpty:true}` → use that tab id (old ids die between turns).
2. Navigate to `https://www.facebook.com/reels/create`.
3. **Upload the HQ file in pieces** (the upload tool allows under 10 MB per call, and a batch counts as one call):
   - `split -b 9000000 -d NNN-HQ.mp4 analysis/hqpart_` and `sha256sum NNN-HQ.mp4`.
   - JS: add `<input type=file id=claude_chunks aria-label="claude chunk input">` to the page, with a `change`
     listener pushing `files[0]` into `window.__parts`.
   - `find` its ref, then `file_upload` each piece in its **own** call (not in a batch), in order.
   - JS: de-duplicate by name, sort, `new File(parts, 'NNN-HQ.mp4', {type:'video/mp4'})`; check `size` and SHA-256
     equal the local file. Only then: put it on Facebook's own video `input[type=file]` with a `DataTransfer` and
     dispatch a bubbling `change`; remove the helper input. (The script may throw after dispatch because Facebook
     clears the input — check the screenshot: "Uploading NN%".)
   - Delete `analysis/hqpart_*` afterwards.
4. Click the caption box, type the caption; if a hashtag dropdown stays open, click its first suggestion.
5. **Cover:** click the "Cover" chip on the uploaded-media tile → "Choose a thumbnail" dialog → `find` the dialog's
   file input → `file_upload` `cover.png`. The tile should now show the cover.
6. **Next** → settings: audience Public, **Add AI label ON**, Share to story OFF, Boost post OFF.
7. **STOP.** Screenshot (`save_to_disk`), send it to Teng, list what is filled in. Click **Post** only when he says so.
8. After Post: wait ~30 s, open the Reels tab, read the reel links with JS
   (`a[href*="/reel/"]`) and confirm the new one is there. Give Teng the link.
9. Log: `upload-pack.md` (status, link), `I:\SPRITEBRAIN\social\POSTS.md`, SPRITEBRAIN projects log; run `sync.cmd`.
10. Tell Teng: Facebook shows a lower quality for the first minutes while HD processes.

## Deleting or replacing a Reel
A posted Reel's video cannot be swapped. Replace = post the new one first, confirm both links, then on the OLD reel:
⋯ → Delete → "Delete reel?" → Delete. Only on Teng's explicit OK for that reel; check the URL id before confirming.
The screenshot tool can time out while the dialog is open — use `find` to see the dialog instead.

## If something blocks
Chrome not connected, login page, a changed layout, or an upload that fails twice → stop, tell Teng what happened,
and offer the manual way (he drags `NNN-HQ.mp4` onto "Add video"; Claude does the rest).
