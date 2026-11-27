# YouTube API audit — draft answers (2026-11-24)

**Why:** API uploads from our new Cloud project are locked to private until YouTube's **API Services audit** passes.
After approval, `tools/yt_upload.py` can publish and schedule by itself. Free; Google usually answers in a few weeks.
**Where:** Google's "YouTube API Services – Audit and Quota Extension Form" (find it from the YouTube API Services
"Getting started / audits" help page; Teng opens it signed in as the CHAVZ account). The form's exact questions can
change; these answers cover what it usually asks. Teng submits; Claude never sends it.

## Before the form (needed for the app to go "In production" too)
1. A **public privacy policy page** (text below). Free option: Google Sites (sites.google.com) → new site "Chavz
   Uploader" → paste the text → Publish → copy the link.
2. Google Cloud → Google Auth Platform → **Branding**: app home page = the CHAVZ channel URL
   (`https://www.youtube.com/@chavzai`), privacy policy = the Google Sites link → Save → **Audience → Publish app**.

## Form answers (copy and paste)

**Organization / developer:** Chavz (individual creator, Canada). Contact email: *(Teng's CHAVZ account email)*

**Google Cloud project:** Project name `Chavz Uploader` · Project ID `chavz-uploader` · Project number `994225864721`

**API client name:** Chavz Uploader (desktop script, OAuth client "chavz-pc")

**Is the API client used only by you / your own channel?** Yes. It is a private tool used only by the channel owner
to upload videos to the owner's own YouTube channel (CHAVZ, @chavzai). It is not offered to other users or the public.

**Describe how your API client uses YouTube API Services:**
> Chavz Uploader is a private command-line tool that runs on the channel owner's own computer. The owner produces
> original explainer videos. When a video is finished and approved by the owner, the tool uploads it to the owner's
> own channel with `videos.insert` (title, description, tags, category, made-for-kids = false, the "altered or
> synthetic content" disclosure, and a scheduled `publishAt` time), then sets the custom thumbnail with
> `thumbnails.set` and adds the English caption file with `captions.insert`. It reads back the video's status with
> `videos.list` and the channel name with `channels.list` to confirm the upload. It does not read, store or process
> any other users' data, it does not show YouTube data to anyone, and it does not access comments, analytics or
> other channels.

**Which API methods do you use?** `videos.insert`, `videos.list`, `thumbnails.set`, `captions.insert`, `channels.list`
(mine=true). OAuth scopes: `youtube.upload`, `youtube.force-ssl` (needed for captions.insert).

**Expected usage:** about 1–3 uploads per week (each upload ≈ 1,600 quota units + thumbnail 50 + captions 400).
The default 10,000 units/day is enough — **no quota increase requested**.

**Do you store YouTube data?** No. The tool only keeps the owner's own OAuth token on the owner's computer, and the
video ID it prints after each upload. Nothing is sent to any server other than Google's.

**Who can access the tool / data?** Only the channel owner, on his own PC. The OAuth client secret and token are kept
in a private folder on that PC and are never shared or put in source control.

**Why do you need the audit?** Videos uploaded through our unverified project are locked to private. We want the
tool to upload the owner's own videos as scheduled public videos (the owner chooses the publish time).

**Screenshots / demo (if asked):** Claude makes them: (1) the dry-run output listing title, description, tags and
schedule; (2) the upload log with the new video link; (3) the video in YouTube Studio showing the schedule.

## Privacy policy text (for the Google Sites page)

> **Chavz Uploader — Privacy Policy** (last updated November 24, 2026)
>
> Chavz Uploader is a private tool used only by the owner of the YouTube channel CHAVZ (@chavzai) to upload the
> owner's own videos to that channel through the YouTube API Services.
>
> **What it accesses:** with the owner's permission (Google sign-in), it uploads videos, thumbnails and caption
> files to the owner's channel and reads back the upload status and the channel name. It does not access any other
> person's data.
>
> **What it stores:** only the owner's sign-in token, kept on the owner's own computer. No YouTube data is stored,
> sold or shared, and nothing is sent anywhere except to Google.
>
> **Removing access:** the owner can remove the tool's access at any time at
> https://myaccount.google.com/permissions. Google's privacy policy: https://policies.google.com/privacy.
> This tool uses YouTube API Services; see the YouTube Terms of Service: https://www.youtube.com/t/terms.
>
> Contact: *(CHAVZ account email)*
