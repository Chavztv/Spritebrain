# Phone gallery

The user watches finished videos on their phone in a private Claude artifact, the Chavz Video Gallery. Do this as soon as the user approves a final video, for both reels and showcases. Never add unapproved drafts. Do not ask first: the user already asked for this to happen automatically.

- Artifact slug: `649635f3-d85a-4644-9cb5-bcf9c2232e4d`
- Link: https://claude.ai/artifact/DRQr8wfkzn15fzadCVL7BS
- The page reads its list from the artifact's database, so adding a video does not need a republish.

## Add a video

1. Check the approved render is 20 MiB or less, the upload limit. If it is larger, make a smaller copy in the project's `renders/` folder with ffmpeg, keeping H.264, yuv420p and AAC, and upload that. Never change the approved render itself.
2. Call `upload_asset` with the slug and the file, named `<project>.mp4`. If it refuses because the session cannot read the file, call `request_directory` for `F:\dante\CLAUDE\herk-edit-kit\video-projects`, then retry. Do not copy the file somewhere else to get around that.
3. Read `videos/<project>` with `db_get`.
4. Call `db_write` to save `videos/<project>`, with the asset's `opaque_id` as `assetId`:

```json
{
  "title": "Human Readable Name",
  "type": "Reel",
  "seconds": 29.5,
  "shape": "tall",
  "assetId": "<opaque_id>",
  "addedAt": "<current UTC time, ISO 8601>",
  "favorite": false
}
```

- `type` is `Reel` or `Showcase`.
- `shape` is `tall` for 9:16 and `wide` for 16:9. Read `seconds` and the shape from ffprobe.

## New version of a video already in the gallery

If step 3 finds a document, the user approved a new cut. Use `merge` with `ifVersion` to change `assetId`, `seconds`, `shape` and `addedAt`. Keep their `title` and `favorite`, because they may have changed those on the phone. Set `stage` to an empty string, because any HD copy is now out of date. Then delete the old asset with `delete_asset` so it stops using storage.

## Make HD and For Upload

The gallery has two working folders, set by each video's `stage` field. Favorite only means the user likes a video; it never triggers a conversion.

- `make-hd`: the user tapped Make HD and wants a high-quality copy.
- `for-upload`: the HD copy is finished and sits in `F:\dante\CLAUDE\FOR UPLOAD`.
- Empty or missing: neither.

For each row with `stage` set to `make-hd` and no `hdFailed` field (read with `db_list`; the document id is the project folder name):

1. Render from the project folder to the scratchpad or a temp folder, not straight into `FOR UPLOAD`. This runs on the PC and costs nothing:

```powershell
npx hyperframes render . -o "<temp output>" --quality high --video-bitrate 12M --quiet
```

If the approved version has the Chavz Gold grade (every showcase from `claude-connectors-showcase` on), apply the same grade to the HD copy before comparing, using the `lut3d` filter in `_chavz-kit/grades/README.md` at the same high bitrate. The render alone comes out ungraded.

The approved version is the highest-numbered `renders/draft-vN.mp4`. For `demo` it is `renders/demo.mp4`. `vibe-top5` has no HyperFrames project: its approved version is `vibe-top5.mp4`, and its `out/video.mp4` is already about 19 Mbps, so copy that video stream and add the sound from `out/mix.wav` as AAC.

2. Compare the copy with the approved version: same length, SSIM about 0.99 or higher, and matching loudness and peak. A project's audio may have been fixed after its last render. If only the sound differs, keep the new picture and copy the audio stream from the approved version.
3. If it passes, copy it to `F:\dante\CLAUDE\FOR UPLOAD\<title>.mp4`, confirm the copy is byte-identical, then `merge` `stage: "for-upload"` with `ifVersion`. Remove characters Windows does not allow in file names from the title.
4. If it fails or cannot render, leave it out of `FOR UPLOAD`, `merge` `hdFailed: "<short reason>"`, and tell the user. Do not retry it until they ask.

Never change approved renders. HD copies stay on the PC and do not go in the gallery, because they exceed the 20 MiB limit.

## Finish

Tell the user the video is in the gallery and give the link. Say that nothing was posted publicly. If the upload fails, say so plainly: it never blocks the final summary.
