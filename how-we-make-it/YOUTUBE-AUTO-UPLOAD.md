# YouTube auto-upload + schedule (no browser) — Teng 2026-11-24

**STATUS 2026-11-25: set up, signed in to CHAVZ, app "In production"** (Cloud project `chavz-uploader`, Desktop client `chavz-pc`, privacy page https://sites.google.com/view/chavz-uploader, authorized domains youtube.com + google.com). The login no longer expires weekly. Still unverified: the sign-in shows "Google hasn't verified this app" (Advanced → Go to Chavz Uploader), and API uploads stay private until the API audit passes.

**What it does:** one command uploads an approved video to the CHAVZ channel with title, description, tags, category,
thumbnail, captions, AI label and the **publish time**. After the upload YouTube publishes it by itself — the PC can be off.
No 10 MB pieces: the full HQ file goes in one resumable upload. Cost: **$0** (Google gives ~6 uploads a day free).

- Program: `I:\SPRITEBRAIN\tools\yt_upload.py` (self-test: `--selftest`; check without uploading: `--dry-run`)
- Libraries + secrets: `C:\Users\owner\yt-uploader\` (`.venv`, `client_secret.json`, `token.json`) — **never copy these into SPRITEBRAIN or git**
- Per video: a `youtube.json` in the project folder (template `tools\youtube.example.json`). `publish_at` = local time with zone, e.g. `2026-11-27T19:00:00-05:00` = 7 pm Eastern.

```
C:\Users\owner\yt-uploader\.venv\Scripts\python.exe I:\SPRITEBRAIN\tools\yt_upload.py I:\SPRITEBRAIN\projects\yt-00N-topic
```

## One-time setup (Teng, ~10 minutes, Claude guides)
Use the Chrome window where YouTube Studio shows **CHAVZ** (Browser 1).
1. Open **console.cloud.google.com** → top bar project menu → **New project** → name `Chavz Uploader` → Create. (No credit card needed.)
2. **APIs & Services → Library** → search **YouTube Data API v3** → **Enable**.
3. **Google Auth Platform → Get started** (OAuth consent screen): App name `Chavz Uploader`, your support email,
   Audience **External**, contact email, agree → Create. Then **Audience → Publish app → In production**
   (so the login does not expire every 7 days; the app stays "unverified", which is fine for our own use).
4. **Clients → Create client → Application type: Desktop app** → name `chavz-pc` → Create → **Download JSON**.
   Save it as `C:\Users\owner\yt-uploader\client_secret.json`.
5. Tell Claude "done". Claude runs the first upload; a browser window opens → pick the account that owns **CHAVZ**
   (choose the CHAVZ channel if asked) → "Google hasn't verified this app" → **Advanced → Go to Chavz Uploader** →
   **Allow**. Teng types his own password; Claude never does. From then on it logs in by itself (`token.json`).

## Proven 2026-11-25 (YT-002)
First real upload: full 581 MB HQ in one go, thumbnail + captions set, and **the schedule (publishAt) was accepted even before the audit**. Change the time only AFTER YouTube finishes processing (changes during processing are ignored). A status update resets fields you do not send: the program always sends embeddable/publicStatsViewable/license.

## The Google rule (until the audit)
Videos uploaded through the API by a new, unverified Cloud project are **locked to private** — no public, no schedule.
The program still uploads everything and says so; Teng then sets **Schedule** in Studio (Content → video → Visibility).
To lift it: submit YouTube's free **API Services audit / compliance form** for the project (Claude drafts the answers:
"private tool, uploads our own videos to our own channel"). Approval usually takes a few weeks. After that,
`publish_at` works by itself.

## "Safe to turn off" alerts (Teng 2026-11-25)
- Claude app push notification after every upload (only arrives when Teng is away from the PC).
- WhatsApp via CallMeBot (free, personal use): `yt_upload.py` texts Teng when `C:\Users\owner\yt-uploader\whatsapp.json` = `{"phone": "+<country><number>", "apikey": "<key>"}` exists. **Not active yet:** on 2026-11-25 the CallMeBot bot was full ("check back in a few days"). Setup: callmebot.com/blog/free-api-whatsapp-messages, add the bot number shown there, WhatsApp it "I allow callmebot to send me messages", it replies with the APIKEY. A failed alert never fails the upload.

## Rules kept
- **Standing rule (Teng 2026-11-25, SPRITEBRAIN rule 17):** upload + schedule every finished YouTube video without asking; Claude picks the slot: Tue–Thu 5:00 pm Eastern, never on/around US holidays, ≥24 h after upload, ≥3 days apart. Then send "✅ Uploaded — safe to turn off the PC" + time + link.
- AI label ON (`ai_used: true` → "altered or synthetic content"), not made for kids, no links to the Taglish pages.
- Log after every upload: `upload_report.py mark <video> YOUTUBE uploaded --link https://youtu.be/<id>`, `social/POSTS.md`.
