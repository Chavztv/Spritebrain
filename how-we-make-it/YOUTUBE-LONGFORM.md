# How we make a Chavz long-form YouTube video

The recipe behind **YT-001 Character.AI** (made 2026-11-22). Follow it for every English long-form video on **@chavzai**.
Working example of every step: `next-videos/yt-001-characterai/` (script, research, assets) and `projects/yt-001-characterai/film/` (the film code).

## 0. The channel rules (never break)
- **YouTube @chavzai = English, 16:9 (1920×1080), US audience.** No Tagalog, no Philippine references, no links to the Taglish pages (memory: youtube-english-16x9).
- **Script style: "Case Drama" (Teng 2026-11-24)** — every script follows `how-we-make-it/YOUTUBE-HOOK-STYLE.md` (flash-forward open, one big question answered at the end, episodes ending on cliffhangers, open loops, twist at ~70 %).
- **Niche: Business & tech stories** (chosen by Teng 2026-11-22; research in `next-videos/YOUTUBE-LONGFORM-NICHES.md`).
- **Story, not advice.** YouTube does not pay AI personas giving finance/health/legal advice. Chavz explains what happened, never tells people what to do with their money, health or legal problems.
- **Every video is original** (own script, own scene plan). No templated copies (YouTube "inauthentic content" rule).
- **Length 8:00 or more** (mid-roll ads need 8 min). Aim for an 8–10 min script (~1,250–1,500 words).
- **Disclose AI**: AI-made voice and character, AI images, drawn illustrations → description + YouTube's "altered or synthetic content" setting.
- Teng's general rules still apply: stills before any render · small preview before HQ · ask before spending more than ~$1 · never upload without his OK (Teng uploads YouTube himself, it's on another Google account).

## 1. Topic
1. Search what's in the news now (WebSearch, extended): company collapses, big deals, tech failures, lawsuits.
2. Pick stories with a **beginning, a twist and an ending** (e.g. "$2.7B in 2024 → $20M bid in 2026").
3. Give Teng 5 topics with a working title, the story in 2 lines, "why now" and risks. He picks one.

## 2. Script (`next-videos/yt-NNN-<slug>/SCRIPT.md`)
- **Structure:** cold open (0:00–0:40, the shocking contrast + "I'm Chavz. Let's open the file.") → 6–7 chapters with titles → the lesson → outro ("I'm Chavz. If you want more stories like this, how tech money really moves, subscribe. Next time we'll open another file.").
- **US English, short sentences, spoken style.** Run the humanizer rules (no "it's not X, it's Y", no hype words).
- **Numbers written as spoken words** in the voice text ("two point seven billion dollars").
- **FACTS table** at the bottom: every claim + source + status (✅ 2 sources / ⚠ confirm / ❌ unverified = cut). Check every ⚠ before the voice is made. One weak source = leave it out.
- **Sensitive parts** (deaths, kids, crimes): one or two factual sentences, no details, and the right help line on screen (e.g. US 988).
- Too short for 8 min? Add **sourced** facts (user numbers, who ran the company, what the deal did NOT include), never filler.
- Teng approves the script ("ok go") → status APPROVED in the file.

## 3. Pictures: stock first
Order (Teng 2026-11-22): **`stock/` → Wikimedia Commons → Magnific website (free) → paid only with OK.**
- **AI scenes:** Magnific website in Teng's Chrome → Image Generator → **Google Nano Banana 2.1, 16:9, 1K, ∞ ON** (Relax mode = free, one image at a time, ~25 s). Use the stock prompt ending (`stock/STOCK.md`). **No text, no logos, no real faces** in AI images. Download with the Magnific connector `creations_search` (free) + curl. **The Magnific connector's own generate tools always cost credits**, so generate on the website.
- **Logos:** Wikimedia Commons public-domain files (never AI-drawn logos). API: `commons.wikimedia.org/w/api.php?action=query&titles=File:<name>&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=1600`; go slowly (it throttles), send a User-Agent.
- **Real people:** check Commons for a free photo → if none: an **unedited frame from a public talk/podcast** (yt-dlp `-g` + ffmpeg `-ss`, grab 8 frames, pick a clean solo shot, credit it) for the introduction + **comic-style drawings** made on Magnific from that frame (reference image + "clearly a hand-drawn illustration… thick ink, flat violet/gold, halftone") for story moments. **Never Getty/news photos, never photo-real edits or new poses of a real person** (memory: real-people-visuals).
- **Every new picture → copy into `stock/` + a row in `stock/STOCK.md`** (file, what it shows, tags, source/licence, prompt).
- Log sources for the description in the video's `assets/CREDITS.md`.

## 4. Look: the long-form style (Teng: "Mix all three")
| Scene kind (`scenes.js`) | Look | Use for |
|---|---|---|
| `title` | **C Night Desk**: deep violet glow, "CHAPTER n", huge Anton title (last line gold), scrolling gold news ticker on top | chapter starts, intro, outro |
| `case` | **A Case File**: dark desk, cream paper cards typing themselves, red stamp, red string between two cards | facts, quotes, lists, documents |
| `ledger` | **B Ledger**: cream grid, bars **drawn to true scale**, big numbers, side words | money and numbers |
| `score` | Ledger scoreboard with ✓ / ✕ rows that appear on their words | "who won" endings |
| `photo` | full-screen stock/AI image, slow zoom, dark left side, logo cards, big stacked words (gold key word) + mono sub line | most story beats |
| `big` | one huge punch line on black/violet (or darkened image) | key phrases ("GOOGLE: NO.", "TOTALLY LEGAL.") |
| `noam` (person card) | real talk frame in a white photo card + name in big words | introducing a real person |
Brand: violet `#7C3AED` / light violet `#9A8BF2` / gold `#FFD23F` / ink `#111` / white; red `#E62D2D` for bad news. Fonts: Anton (titles), Space Mono (cards, subs), Poppins ExtraBold (captions).
**Attention words**: every scene shows the 1–3 words the viewer must remember, big, with a real logo when a company is named.

### Chavz on screen (mix of two)
- **Square head** (talking face in the violet-bordered rounded box, from 008) on `case`, `ledger`, `score` and person scenes, bottom right, so the info has room.
- **Full-body Chavz** on `title`, `photo`, `big`: bottom right (bigger on titles), a **pose for the first ~1.3 s** of the scene (surprised, shrug, point-up, thinking, wave…), then talking. No laugh/grin pose (memory: no-big-toothy-grin).
- Always on top of the caption, never covering words (rule 13). Text column stays left (x 110–1460), Chavz right (x ≈ 1560–1840).
- **Captions**: violet bar, Poppins 50 px, the spoken word on gold, max ~5 words, centred at x 820 so they never hit Chavz.

## 5. Voice
- **Chavz's own voice** (ElevenLabs connector, voice `xQBcWvYBG6iJ8RZdy3Jj`, model `eleven_v4`; Teng chose it over US narrators 2026-11-22).
- **Estimate first** (`estimate_only`): ~1 credit per character, ~$1.1–1.3 for an 8-min script → tell Teng, it comes out of the monthly plan.
- Optional: 3 short voice samples of the cold open (~$0.30) when trying a new voice.
- Generate in **2 parts** (split at a chapter), 1 take each, join with 0.6 s gap: `ffmpeg … concat` → `voice/<name>-voice-full.mp3`. Teng listens before the film is built.

## 6. Timing + English lip-sync (YouTube only)
In `projects/yt-NNN/film/`: `python prep_voice.py`
1. Whisper (offline): `F:/dante/CLAUDE/CHAVZ_PHASE1B/venv/Scripts/python.exe -I <skills>/chavzvideo/scripts/transcribe.py voice.mp3 <dir> --model medium` (~4 min, run in background).
2. `prep_voice.py`: script words + Whisper times (difflib alignment, needs >90% match) → `voice/words.json` with the **script's spelling** (names right in captions); pads 1 s before / 3 s after → `voice.wav`, `meta.json`.
3. **Rhubarb Lip Sync** (`tools/rhubarb/…/rhubarb.exe -r pocketSphinx -d dialog.txt -f json --extendedShapes GHX`) listens to the audio → `tools/english_lipsync.py` → `voice/mouth.json` (Teng's mouth rules: no smile, tongue or scream mouths). **YouTube only**; Taglish reels keep `taglish_lipsync.py` (memory: english-lipsync-rhubarb).

## 7. Build the film (copy `projects/yt-001-characterai/film/` as the template)
- `index.html` = the engine (scene kinds, Chavz, square head, captions, grain, sound events). Usually unchanged.
- `scenes.js` = **the only file you write per video**: one line per scene, `a:` = the narration phrase where it starts (matched in order; apostrophes and "Character.AI" are handled), `kind`, `img`, `logos`, `words`, `sub`, `pose`, `cards`, `bars`, `rows`. ~1 scene per 8–9 s (55 scenes for 8 min).
- Copy into the film folder: `chavz2/` (sprite kit), `fonts/`, the stock images used (`assets/ai`, `assets/logos`, `assets/illus`, person frame).
- `mix.py` = quiet documentary bed (VSCO 2 strings/pizz, A minor, 84 BPM), a swell (timpani + low brass + violins) on every chapter title, xylophone on bar rises, whoosh/typing/stamp foley, ducked ~16 dB under the voice.

## 8. Check → preview → HQ
Commands from `C:/Users/owner/lemo-opuscar` (`export LIB=$PWD`):
1. **Stills**: `node core/render/still.mjs <film> --range 2:482:8 --size 1920x1080 --out <film>/out/sheet` → contact sheets (30 frames each) → look at every frame: text overlap, invisible text, stamps on text, Chavz covering words. **Fix in the shared code so all scenes get it**, re-render the full sheet, send to Teng.
2. Teng: "render preview" →
   `node core/render/events.mjs <film>` · `.venv/Scripts/python.exe <film>/mix.py` (slow, ~15 min: run in background) ·
   `node core/render/video.mjs <film> --fps 30 --size 1280x720 --workers 3 --out <film>/out/preview-video.mp4` (~3 min) ·
   `LEMO_COLOR=bt709 sh core/render/mux.sh <video> <film>/out/mix.wav <project>/yt-NNN-preview.mp4 30 0` (→ −14 LUFS) ·
   phone copy under 30 MB: `ffmpeg -i preview.mp4 -vf scale=960:540 -c:v libx264 -preset slow -b:v 380k -maxrate 500k -bufsize 1000k -c:a aac -b:a 64k -movflags +faststart preview-phone.mp4`.
   Spot-check frames from the real video (ffmpeg `-ss`) and the lips in close-up.
3. Teng OKs the preview → **HQ 1080p** (same commands, `--size 1920x1080`), thumbnail, upload pack.

## 9. Gotchas we hit (so they don't happen again)
- The canvas is 1920×1080: keep `canvas{width:100vw;height:100vh}` or a 720p render crops the picture.
- Keep the PC awake during long renders (`request_keep_awake`); sleep kills the hidden browsers ("Target page… has been closed").
- Windows Python can't read `/i/...` paths: use `I:/...` or cd first.
- Don't `rm -rf` the folder you're standing in (blocked by the safety check); just overwrite stills.
- Second case cards are narrow: long lines auto-shrink; keep card lines ≤ ~26 characters.
- Ledger side words must be dark (cream background); bars to true scale make small numbers tiny (that's the point).
- A scene shorter than ~1.5 s flashes by (e.g. "So let's count."): anchor the next scene later.
- Files over 30 MB don't reach Teng's phone: always send the phone copy.

## 10. Upload pack (Teng uploads)
English title (3 options), description (story summary, chapters with timestamps from `scenes.js` titles, sources from CREDITS.md, AI disclosure lines), tags, thumbnail 1280×720 (style F adapted to 16:9: yellow/black, big Chavz reaction face, 2–4 words, the two contrasting numbers), category Education or News & Politics, "altered or synthetic content" = yes, upload at US evening time.
