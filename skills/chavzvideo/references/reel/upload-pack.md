# Upload pack

Every reel and showcase gets one, written from the approved script and sent for review with each draft. It is everything the user needs at upload time. Making it does not post anything.

## Make it

From the project folder, after the build has written `assets/plan.json`:

```powershell
F:\dante\CLAUDE\Wav2Lip\.venv\Scripts\python.exe ..\_chavz-kit\template\make_srt.py
```

That writes `renders/captions.srt`, with the same spelling as the on-screen captions. Then write `renders/upload-pack.md`, using `video-projects/claude-connectors-showcase/renders/upload-pack.md` as the format:

- **Title:** Taglish, 100 characters at most, with the hook from the script. Use the same hedges as the script, such as "baka".
- **Description:** two or three short lines on what the video covers, then the honest notes, the real source or setup links, the ending question, and 3 to 5 hashtags.
- **Short caption:** one or two lines for Facebook, Instagram and TikTok.
- **Tags:** for YouTube.
- **Files:** the video, thumbnail and subtitle names.
- **Before posting:** anything still unchecked from the review file, and a reminder to check each platform's AI disclosure rule, because the voice and character are AI-made.

## Rules

- Never promise more than the video says, and never add a claim that is not in the script or its sources.
- Keep the video's honest notes in the description: `Sample data`, not tested, and anything that is opinion.
- Links must come from the checked sources in the review file. Never invent one.
- No comment gates, such as "comment a word to get the link". Give the links.
- Use plain text for product names. No logos.
- When the script changes, update the pack and run `make_srt.py` again.
