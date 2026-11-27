# SPRITEBRAIN — Chavz video brain

**Everything about Teng's video editing lives here**: the character (Teng's sprite self), the voice, the brand, the
templates, the tools, the finished projects and the rules. Read this file before any video work.

Owner: Teng (Chavz). Created 2026-11-11.

## The standing rules (VERY STRICT)

1. **Save everything video-related here, and keep it current.** After any video is made, approved, or any asset,
   rule, template or tool is changed or improved: copy it into SPRITEBRAIN (run `sync.cmd`, or copy by hand),
   update this file's notes, and commit. SPRITEBRAIN is the source of truth for "how we make videos".
2. **Our character is Teng's sprite self — `character/`.** Use the real sprite art. **Never pixelate it, never
   redraw it as a different mascot.**
3. **Every Lemo-Opuscar style: replace its character with our sprite** — the way chavzloop 001 replaced the Living
   Screencast mascot. Same moves, same spots, same size as the style's character; real lip-sync and blink.
   Recipe: `lemo/LEMO-CHARACTER-RULE.md`.
4. **Our own styles live in `CHAVZ STYLE THEME/`** — `spriteoriginalcharacter` (was `screencast`, the 001 look) → inside it `square head` (`squarehead`, was `chavzsquare`, the default) and `green-maestro` (`greenmaestro`, 9:16 tips reel) — and `box style` → inside it `box violet` (`boxviolet`) and `box pink` (`boxpink`, the approved Mahal test) — and **`manga style`** (`manga`, 2026-11-26: colored anime/manga with Teng's anime self in glasses — anime scene with lip-flap, manga page, motion manga reel). **House style square head (002 v2, 2026-11-11) is the look of every video** — full guide `CHAVZ STYLE THEME/spriteoriginalcharacter/square head/STYLE.md`, template code next to it. (Earlier: the approved chavzloop look (001 v5) `projects/chavzloop-001-screencast/` and the
   `chavzvideo` skill, loop mode (backup in `skills/chavzvideo/`).)
5. **The lineup: `next-videos/LINEUP.md`.** When Teng asks about the next video / the lineup, show that list.
   Teng picks; nothing is made or paid for until he does. Keep it current (new ideas in, done videos out).
6. **Video names: `<skill>-<NNN>-<style short>`**, e.g. `chavzloop-001-screencast`, `chavzloop-002-pixel`. The style is chosen inside
   the video skill, never a skill per style.
7. **Our 3 skills (merged 2026-11-11):** `/chavzscript` (ideas + scripts) → `/chavzvideo` (loop / reel / showcase)
   → `/chavzmanager` (lineup, upload queue, posting, numbers). Old names (chavzloop, chavz-reel, chavz-showcase,
   chavznext, chavzsocialmediamanager, the chavz-researcher agent) are retired; backups in
   `skills/_old-before-merge-2026-11-11/`.
8. **Brand style (Teng 2026-11-12): `brand/BRAND-STYLE.md`** — light violet · white · yellow · black; gold-bordered hero words; violet word-highlight captions. Every video, any style.
9. **Fix with screenshots, render only on Teng's OK** — show stills of each fix; never render the full video until he says so.
10. **Every loop ends seamlessly into its first line (Teng 2026-11-12, all videos).** Words: the last line stops on a cut-off connecting word and line 1 finishes the sentence. "Kasi—" is one choice, not the only one: any connector works if it joins naturally to line 1 ("Kaya—", "Dahil—", "Pero—", "Kasi nga—", "Ito ang—", "So—"); pick the one that fits line 1 best and vary it between videos, so the seam reads as ONE sentence with no word said twice ("Kasi sa Tagalog—" + "Sa Tagalog…" = wrong; "Kasi—" + "Sa Tagalog…" = right). Picture: last frame = frame 0. Sound: voice and music carry across the seam. Check every script by reading the last line + line 1 out loud together before showing Teng, and check every render with the loop check.
11. **Trials live in `trial-version/` (Teng 2026-11-12).** A trial is Teng's own copy (not in the lineup, no number, not for posting); its script and notes sit in `trial-version/`. **Every trial HQ render goes into `trial-version/Trial HQ/`, and ONLY HQ render videos go there (no notes, no other files)**, named **`<style>-HQ-<aspect>.mp4`**: style first, aspect ratio last, written `16x9` / `9x16` because Windows does not allow ":" in file names (e.g. `boxpink-HQ-16x9.mp4`); if that name is taken, add the topic after the style (`boxpink-ingat-HQ-16x9.mp4`). Real lineup videos keep using `projects/` and `FOR UPLOAD/`.
12. **STOP warning (Teng 2026-11-12).** Check the real usage gauge (`get_usage`: the 5-hour limit and the weekly limit, in % used) at the start of every task and before every big step (renders, generations, long builds). **At 80% used → send `handoff/STOP-WARNING.gif` + a giant "⚠️⚠️ STOP WARNING: WRAP UP NOW ⚠️⚠️" and write the hand-off** `handoff/HANDOFF-<date>-<time>.md` (done, left, exact paths, next step) with `handoff/LATEST.md` pointing to it, then commit. At 90% → finish only the step in hand. The system's usage-limit notice also counts. Every new session reads `handoff/LATEST.md` first.
13. **Where Chavz stands: universal, every video and every style (Teng 2026-11-12).** (1) Empty space in a scene → Chavz goes BIG there. (2) He always stands ON TOP of the caption, never behind it: feet at or above the caption's top edge, including jumps and the square head. (3) He never covers words; when text arrives in his space, he jumps once to a free spot. Check every still for this before showing Teng. Code example: `CAPTOP` + `bigToSmall()` in the box pink template/Ingat film.
14. **No source labels on screen: universal (Teng 2026-11-12).** Never draw the photo/film/B-roll source name on the picture ("PHOTO · YZJAY 2024 · …", "FILM · DINING TOGETHER · USA 1951", "B-ROLL · NANO BANANA 2.1 · MAGNIFIC"). Credits that a licence requires go in the project's `CREDITS` file and the post caption instead. Code: `tag()` skips any text starting with PHOTO / FILM / B-ROLL (box templates).
15. Teng is not a developer: explain in plain, short English or Taglish, give exact paths, ask before anything
   paid over about 1 US dollar, and never post or upload without his go-ahead.
16. **Stock first, then Magnific (Teng 2026-11-22).** Every picture for a video: look in `stock/` (index `stock/STOCK.md`) → Wikimedia Commons → make it on the Magnific website (free Nano Banana) → paid only with OK. Every picture we make is copied into `stock/` with a row (prompt, tags, licence) so it can be reused. YouTube long-form videos follow `how-we-make-it/YOUTUBE-LONGFORM.md`.
17. **YouTube uploads run by themselves (Teng 2026-11-25).** Every finished @chavzai video is uploaded with `tools/yt_upload.py` and **scheduled at Claude's best US time without asking Teng** (Tue–Thu 5:00 pm Eastern, no US holidays or the days around them, ≥24 h after upload, ≥3 days between videos). Then Claude sends "✅ Uploaded — safe to turn off the PC" with the time + link and logs it. Facebook / Instagram / TikTok posts still need Teng's OK each time. Guide: `how-we-make-it/YOUTUBE-AUTO-UPLOAD.md`.
18. **Follow the views (Teng 2026-11-25).** After every numbers check, rank our videos by views (`social/WHAT-WORKS.md`: per platform + what the winners share) and choose/suggest the next videos from what is working. Check numbers at least weekly and a few days after each post.

19. **Realism Content is its own content type (Teng 2026-11-26).** Real-people cinematic short dramas (Teng + Heidi from real photos, Higgsfield /short-drama `realism_cinematic`, 9:16, Taglish) live in **`Realism Content/`** — read its `README.md`, `RULES.md` and `WORKFLOW.md` before making one. Voices fixed: Dante = Chavz, Heidi = Starla (stock) for every line until Heidi records her own; never Heidi's clone unless asked; every line synced to the mouth (`Realism Content/SYNC.md`). Names `realism-<NNN>-<topic>`.

## Map

| Folder | What's in it |
|---|---|
| `character/master/` | `chavz-fullbody-master.png` (2160×3840 cutout — the original), `master-on-white.jpg` (for image-edit references), `CHAVZCHARACTER.jpg` |
| `character/kit-default/` | **Approved talking kit** (Higgsfield, black jacket, 2026-11-07): `character/base.png`, `blink.png`, `swaps/{closed,small,open,wide,round}.png`, `placement.json`, build scripts, preview |
| `character/poses/` | **Pose kits** made 2026-11-11: `point`, `cheer`, `shh` (no lip-sync), `thumbs` — each with base/blink/swaps on the approved head; `_raw/` = the Magnific generations; `kits-check.jpg` |
| `character/library/` | **Character library (2026-11-12)** — 22 body-language poses, 13 face states (9 lip-sync mouths for Rhubarb + 4 eyes, all aligned), turnaround sheet; transparent PNGs, README inside. Made on Higgsfield. Use these in every new video |
| `character/small-sprite/` | Transparent 420×720 versions of every pose (`<pose>/{base,blink}_s.png`) + `swaps/*_s.png` — what Lemo films use for the small hopping character |
| `character/outfits/` | Approved outfit kits `ny-knicks`, `la-dodgers`, `varsity-mm` (⚠️ real trademarks — flag for monetized posts), `_source-outfits/`, `_review/` |
| `character/kit-old-backup/` | The first talking kit (backup only) |
| `character/legacy-bighead/` | The older chavz-bighead sprite faces (history; not for new videos) |
| `voice/` | `VOICE.md` (Chavz voice settings + rules), `elevenlabs-credits.json` (snapshot of the running balance), `elevenlabs-downloads/` |
| `brand/` | Profile picture, Facebook cover, YouTube banner, `social-launch-plan.md`, `make_brand.py` |
| `grades/` | `chavz-gold.cube` (brand grade for chavz-reel / chavz-showcase), `chavz-kape.cube`, `chavz-signal.cube`, README |
| `templates/` | HyperFrames reel/showcase templates, mix/music examples, sound effects (`showcase/sfx-*.wav`), thumbnail templates (9:16 and 16:9) |
| `CHAVZ STYLE THEME/` | **Our own styles** (README inside): `spriteoriginalcharacter/` (001 look: `template/`; inside it our modified **`square head/`**) `box style/` (inside: `box violet/`, `box pink/`) and **`manga style/`** (anime scene · manga page · motion manga) — each a `STYLE.md` guide + `template/`; always with `brand/BRAND-STYLE.md` |
| `lemo/` | `LEMO-CHARACTER-RULE.md` (swap any style's character for our sprite), `STYLE-SHORT-NAMES.md` (one short word per style, used in video names), `styles-ready/STYLES-READY.md` (**tracker only** for the 66-style templates; finished styles of our own live in `CHAVZ STYLE THEME/`) |
| `tools/` | Copies of the `chavzvideo` scripts (16). Video: `loopcheck.py` (first = last frame gate), `video_summary.py`, `transcribe.py` (local faster-whisper). Voice + lip-sync: `eleven_tts_timestamps.py` (voice + exact char times), `taglish_lipsync.py` (Taglish mouths, v2), `word_visemes.py`, `check_lipsync.py`, `tighten_voice.py`. Character: `build_pose_kit.py`, `build_swaps.py`, `build_talk_frames.py`, `make_talk.py`, `cutout_white.py` (free white-bg cut-out), **`birefnet_cutout.py` (BiRefNet: free AI background removal on any background, people/art/sprites; install once with `install_birefnet.cmd`)**. Pages: `upload_report.py` (upload tracker), `gallery_studio.py` (Chavz Gallery) |
| `handoff/` | **STOP warning + hand-offs** (rule 12): `STOP-WARNING.gif`, `LATEST.md` (read first in a new session), `HANDOFF-<date>-<time>.md` |
| `trial-version/` | **Trial** (Teng's own copy, not in the lineup): the Ingat trial (SCRIPT.md, IDEA.md) and **`Trial HQ/`** = ONLY trial HQ render videos, nothing else (now: `boxpink-HQ-16x9`, `boxviolet-brand-HQ-16x9`, `boxviolet-violet-HQ-16x9`, `kino-red-HQ-16x9`, all Mahal) |
| `projects/` | Finished videos with everything needed to rebuild them. `chavzloop-001-screencast/` = approved 2026-11-11 |
| `skills/` | Backup copies of our skills `chavzscript`, `chavzvideo`, `chavzmanager` + outside skills `humanizer` (blader/humanizer, MIT) and `social` (coreyhaines31/marketingskills, MIT); `_old-before-merge-2026-11-11/` = the 6 old skills + the researcher agent |
| `next-videos/` | **The lineup**: `LINEUP.md` (list of upcoming videos + status) and one folder per idea with `IDEA.md`. 002 = Part 2 of chavzloop-001 |
| `FOR UPLOAD/` | **Finished HQ videos waiting for Teng's review, approval and upload** — one folder per video with the HQ file, cover, upload pack and `status.json`. Checked automatically at every session start |
| `UPLOADED VIDEOS/` | What was posted, by account and platform: `CHAVZ/FBPAGE`, `CHAVZ/INSTAGRAM`, `CHAVZ/TIKTOK`, `CHAVZ/YOUTUBE` — each video folder has a copy + `POSTED.md` (link, date) |
| `social/` | **The page manager's files** (skill `chavzmanager`): `PAGES.md`, `POSTS.md` (everything posted + links), `STATS.md` (numbers log), `CALENDAR.md`, `COMMENTS.md` |
| `how-we-make-it/` | **Plain-English guide to share**: how we make a chavzloop video from scratch, step by step — `HOW-WE-MAKE-CHAVZLOOP.pdf` (2 pages), `.txt`, `.html` (source of the PDF; re-print with Edge if it changes); **`YOUTUBE-LONGFORM.md`** = the full recipe for English 16:9 long-form YouTube videos (YT-001 Character.AI) |
| `HOME.md` | **Start page** — links to every main note (open SPRITEBRAIN as a vault in Obsidian; `.obsidian/` is git-ignored) |
| `security/` | SkillSpector scans of our skills (`skillspector-<date>/`: reports + plain-English README) |
| `mods/` | `chavz-dashboard/` — panel beside the chat with the next video + upload report (`/chavz`; load with `--plugin-dir I:\SPRITEBRAIN\mods\chavz-dashboard`) |
| `broll/` | B-roll tests (`magnific-tests/`: free Nano Banana → Kling clip) |
| `Realism Content/` | **Real-people cinematic short dramas (2026-11-26)**: `README.md`, `RULES.md`, `WORKFLOW.md`, `SCRIPT-TEMPLATE.md`, `PROMPT-RECIPE.md`, `VOICES.md`, `SYNC.md`, `COSTS.md`, `LESSONS.md`; `template/` (`build_prompts.py`, `edit_edl.example.py`, `cues.example.json`, `revoice.py`); `episodes/realism-001-deadline/` (approved "Deadline", final HQ video + everything to rebuild) |
| `stock/` | **Our picture library (2026-11-22)**: `ai-scenes/`, `illustrations/` (drawn real people), `logos/` (Commons, public domain), `people-frames/` (credited talk frames); `STOCK.md` = index with prompts/licences, `STOCK-SHEET.jpg` = browse |
| `sync.cmd` | Double-click: refreshes SPRITEBRAIN from the working folders, saves a git snapshot, then copies everything to `E:\SPRITEBRAIN-backup` |

## Where the working copies live (sync.cmd copies from these)

- Character kits & brand: `F:\dante\CLAUDE\herk-edit-kit\video-projects\_chavz-kit*`
- Poses: `F:\dante\CLAUDE\chavzloop\poses\`
- Loop reels: `F:\dante\CLAUDE\chavzloop\NNN-*\` (one folder per video)
- Skills: `C:\Users\owner\.claude\skills\{chavzscript,chavzvideo,chavzmanager,social,humanizer}\`
- Lemo-Opuscar library: `C:\Users\owner\lemo-opuscar\`

## Projects log

| Project | Date | Status | Notes |
|---|---|---|---|
| **realism-001-deadline** "Deadline" (Realism Content, 9:16, 39.6 s) | 2026-11-26 | ✅ approved (Teng: "Perfect!") | First real-people cinematic short drama: Teng + Heidi from real photos on Higgsfield /short-drama (`realism_cinematic`, 480p, ~149.6 credits), name cards + subtitles + score; voices replaced: Dante = Chavz, Heidi = Starla (all lines fresh TTS, synced by phrase). ~1,790 ElevenLabs credits (learning; next time ~400). Files + HQ: `Realism Content/episodes/realism-001-deadline/`. Not posted yet |
| **realism-002-isang-payong** "Isang Payong" (Realism Content, K-drama Taglish, 9:16, ~37 s) | 2026-11-27 | ✅ approved (Teng: "Nice good its done") | Rainy-night umbrella romance, Teng + Heidi; Higgsfield /short-drama ~139 credits; voices Dante = Chavz, Heidi = Starla; Tagalog pronunciation fixed by spelling (`ba.sah`, `Sa an.ka`, `balihkat`); every line word-synced. ~1,580 ElevenLabs credits. Files + HQ: `Realism Content/episodes/realism-002-isang-payong/`. Not posted yet |
| trial-boxviolet-mahal "Mahal" (16:9 trial, not for posting) | 2026-11-12 | ✅ approved as the box pink test | Sport design, v8 lip-sync, bold black outline on white text, big intro Chavz jump; files in `projects/trial-boxviolet-mahal/` (HQ `trial-version/Trial HQ/boxpink-HQ-16x9.mp4`) |
| chavzloop-001-screencast "Lahat ng reel ko, gawa ni Claude" | 2026-11-11 | ✅ approved (v5) | Living Screencast; small real sprite replacing the mascot; no idle bob; last jump lands back in his body (= frame 0); voice levelled at the seam; no outro woosh. Voice 830 ElevenLabs credits, poses 260 Magnific credits. **Posted to FB 2026-11-11:** https://www.facebook.com/reel/3007737222925336/ (HQ repost with cover; the first low-quality post was deleted). **IG 2026-11-11:** https://www.instagram.com/reel/Dfn_uILtJcM/ |
| chavzloop-002-screencast "Iisang utak" (Part 2) | 2026-11-11 | ✅ approved (v1) | Living Screencast from the 001 template; SPRITEBRAIN + CLAUDE.md story; all 3 claims tested first (proof in next-videos/002…/proof). Voice 2 takes = 1,460 credits (digits read as "dalawa" on take 1). **Posted to FB 2026-11-11:** https://www.facebook.com/reel/1170358128669463/ · **IG 2026-11-11:** https://www.instagram.com/reel/DfoA1TfNcHM/ |
| **yt-002-ai-graveyard** "Who Killed the AI Apps of 2026?" (YouTube @chavzai, English 16:9, 9:01) | 2026-11-24 | ✅ approved (HQ, no preview at Teng's ask) | First video in our **Case Drama** hook style (`how-we-make-it/YOUTUBE-HOOK-STYLE.md`: flash-forward, one big question, 7 episode cards, cliffhanger stingers, twist, reveal). Film from the YT-001 engine + new kinds `episode`/`grave`/`board` (drawn graveyard + case board, no new AI images; 7 stock scenes reused). Voice ElevenLabs 7,990 credits ($1.33); Pocket TTS installed as free backup (`next-videos/yt-002-voice-test/`). Facts rechecked 2026-11-24 (caught Humane = Feb 2025). **YouTube scheduled Tue Dec 2, 5 pm ET:** https://youtu.be/T3TvZ8dXbCo (first upload by tools/yt_upload.py) |
| chavzloop-003-hologram "I-scan natin ang isang Claude skill" | 2026-11-23 | ✅ approved (HQ v1) | First Sci-fi Hologram HUD loop, brand colours (violet = hologram hue, gold = locked values + hero borders). One continuous HUD shot in one canvas file (`film/index.html`, from the 008 template): wireframe folder on a projector pad, target locks, leader lines, rolling titles; our real skill files redrawn. 3 tests passed first (proof in `next-videos/003-hologram-skill-scan/proof/`, incl. a fresh agent picking chavzscript on "gawa ka ng script"). Square head 18.7–28.3 s; synthesized score (saw arp, half-time in the square head, drop at 33 s). Voice 1 take = 721 credits. **Posted to FB 2026-11-23:** https://www.facebook.com/reel/1296549022645574/ · **IG 2026-11-23:** https://www.instagram.com/reel/DgGB8ebyXTg/ · **TikTok 2026-11-23:** https://www.tiktok.com/@chavz.ai/video/7711438623731928328 |
| chavzloop-008-kino "Wala akong editing app" | 2026-11-19 | ✅ approved (v1, Teng: "I LOVE THIS EDITING") | First 9:16 kino-montage loop, in the brand colours (violet replaces red, B/W print, gold hero borders). Topic from the trending check; 5 tests passed first (proof in `projects/chavzloop-008-kino/proof/`). Our real frames/code as the "evidence"; square head 14.1–24.2 s; Chavz drops down the right edge back into frame 0. Voice 1 take = 760 credits. **Posted to FB 2026-11-19:** https://www.facebook.com/reel/2239720576577816/ |
| **yt001-characterai** "Google Paid $2.7 Billion. Two Years Later, It Went Bankrupt." (YouTube @chavzai, English 16:9, 8:04) | 2026-11-22 | ✅ preview v2 approved → HQ in FOR UPLOAD | First long-form YouTube video (niche: business & tech stories). New long-form style = Night Desk titles + Case File cards + Ledger numbers + photo scenes; square head mixed with full body; Chavz voice (eleven_v4, ~7,340 credits); English lip-sync = Rhubarb (YouTube only); 10 free Magnific images, Commons logos, Noam talk frame + drawings (now in `stock/`). Recipe: `how-we-make-it/YOUTUBE-LONGFORM.md`. Files: `projects/yt-001-characterai/`, research + script `next-videos/yt-001-characterai/` |
| chavzloop-009-new "buwaya" (idea) | 2026-11-12 | 🔍 breakdown only | Source link broken down (ideas only, no video yet): `projects/chavzloop-009-new/BREAKDOWN.md` |

## Change log

- 2026-11-27 — **Online text mirror:** private GitHub repo `Chavztv/spritebrain` holds every .md/.py/.json/etc. (no media, no keys) so Claude can read SPRITEBRAIN with the PC off. Update it whenever the PC is on: pack the text files → push (Claude does it). Media lives on the PC + Higgsfield library.
- 2026-11-27 — realism-002 "Isang Payong" finished and approved; Realism Content: STRICT sync-before-showing rule (SYNC.md, RULES 11), Tagalog spelling fixes (VOICES.md, RULES 12), lessons added.
- 2026-11-27 — **MAGI-2 motion manga** saved in `CHAVZ STYLE THEME/manga style/MAGI-2-MOTION-MANGA.md` (keyframe with nano_banana_2 → magi_2 10 s 1080p with sound, 25 credits; approved "temple fight" test, original hero + monsters). **realism-002-isang-payong** K-drama Taglish script approved, saved in `Realism Content/episodes/` (not made yet).
- 2026-11-26 — New content type **`Realism Content/`** (rule 19): full guide, rules, prompt recipe, voices (Chavz + Starla), sync method, costs, lessons, templates incl. tested `revoice.py`; first episode `realism-001-deadline` approved by Teng ("Perfect!").
- 2026-11-26 — **BiRefNet background removal (Teng):** `tools/birefnet_cutout.py` (rembg + BiRefNet models, CPU, free, offline after the first model download) + one-click installer `tools/install_birefnet.cmd`. **Installed and tested 2026-11-26** (rembg 2.0.88, model `birefnet-general` in `C:\Users\owner\.rembg\models`; test cut of the master sprite: `tools/birefnet-test/master-on-white_cut.png`). Use it whenever a cut-out is needed (characters, panels, products, photos) instead of paid background removal; `--model anime` for drawn art. `cutout_white.py` stays for plain white backgrounds.
- 2026-11-26 — **New style `manga style`** (`manga`, Teng): `CHAVZ STYLE THEME/manga style/` — STYLE.md + `template/` (manga_draw, make_page, motion, make_soundtrack, anime_scene_lipflap, Komika + Anton fonts) + `reference/`. Teng drawn as his anime self with round glasses (master ref inside; exception to rule 2 for this style only), friend Mika (voice Camille). First trial story **DEADLINE**: 5 colored panels (Magnific ~610 credits) → manga page + 19.6 s motion manga reel (pans, popping bubbles, rain, shake, voices Chavz + Camille 283 ElevenLabs credits). Lessons: characters look at each other (camera only for the last line); edits in `images_retouch` mode edit stay pixel-aligned (never quality high = 270 credits); audio/images are saved through the Claude app's built-in browser on the PC when the cloud cannot download them.
- 2026-11-24 — **YouTube auto-upload (no browser):** `tools/yt_upload.py` uploads a video with all details + publish time through the YouTube API (full HQ, no 10 MB pieces); after upload YouTube publishes on schedule with the PC off. Setup + Google audit note: `how-we-make-it/YOUTUBE-AUTO-UPLOAD.md`. Secrets stay in C:/Users/owner/yt-uploader (not in git).

- 2026-11-24 — **YouTube "Case Drama" style (Teng):** every YT script follows `how-we-make-it/YOUTUBE-HOOK-STYLE.md` (short K-drama retention tricks). First use: YT-002. **Pocket TTS** (free local English voice) installed as backup for the YT voice: `C:\Users\owner\pocket-tts`.

- 2026-11-23 — **chavzloop-003 (hologram HUD, 9:16)**: `projects/chavzloop-003-hologram/film/` = reusable 9:16 hologram template (wireframe engine `wire()`/`P()`, `plate()`, `tbox()`, `leader()`, `rollStr()` in one canvas file) + synth `mix.py` (no samples). `build.sh` = small preview, `build.sh hq` = HQ master.

- 2026-11-19 — **Default cover = style "F"** (Teng loved it): `tools/make_cover.py` — yellow/black, big reaction face, video screen on top (versus or single). New `cover-F.png` for 001, 002, 008; neon `make_cover_oldstyle.py` + `cover_variants.py` kept as alternatives.

- 2026-11-19 — **Default cover style = neon "old-page" look** (Teng): `tools/make_cover_oldstyle.py` (shocked sprite + hologram of a real frame + "…?!" hook). New covers `cover-v2.png` for 001, 002, 008; reference `social/old-page-thumbnails/`. The 54K page "Tobias adam" is now **Chavz** (renamed, new bio/links/cover, old reels deleted) — see `social/PAGES.md`.

- 2026-11-19 — **chavzloop-008 (kino-montage, 9:16)**: new 1080×1920 kino film in one `index.html` (`projects/chavzloop-008-kino/film/`), built from the Mahal kino trial engine — reusable as the 9:16 kino template. Voice padded 0.3 s at the start so the loop seam breathes; mix = 26 bars at 119 BPM, soft first/last bar.

- 2026-11-16 — **Second copy on E:** `sync.cmd` now also copies all of SPRITEBRAIN (notes, git snapshots **and videos**) to `E:\SPRITEBRAIN-backup` (internal disk). Never deletes there. Obsidian installed; open `I:\SPRITEBRAIN` as a vault (`.obsidian/` is git-ignored).

- 2026-11-12 — **New style `green-maestro`** (`greenmaestro`) under `spriteoriginalcharacter/`: 9:16 tips reel cloned from a creator edit (full Chavz ↔ black cards with one green word), template from the clone-dashboard trial.

- 2026-11-12 — **Rule 14 (universal):** no source labels on the picture; credits go in CREDITS + the post caption.

- 2026-11-12 — **Rule 13 (universal):** Chavz big in empty space, always on top of the caption (never behind), never covering words, in every video and style.

- 2026-11-12 — **HQ names (Teng):** style first, aspect ratio last: `<style>-HQ-<aspect>.mp4` (`boxpink-HQ-16x9.mp4`; `16x9` because ":" is not allowed in Windows file names). Trial HQ files renamed.

- 2026-11-12 — **`trial-version/` made (Teng):** the Ingat trial folder renamed `trial-version/`; inside it `Trial HQ/` holds ONLY trial HQ render videos (rule 11). The Mahal HQs are in there (`boxpink-HQ-16x9.mp4` = the approved one).

- 2026-11-12 — **Free B-roll proven:** Magnific website in Teng's Chrome (unlimited): Nano Banana 2.1 picture (free until 2026-11-22) → Kling 2.5 at 720p, 0 credits. Test clip `broll/magnific-tests/`. Through the Magnific MCP it always costs credits.

- 2026-11-12 — **Renamed (Teng):** `CHAVZ STYLE THEME/box violet/` → `box style/box violet/`, and its `sport/` → `box style/box pink/` (short name `boxpink`).

- 2026-11-12 — **Box pink approved** (tested as "Box Violet · Sport") as the look for calm Taglish essay videos over archive footage: template `CHAVZ STYLE THEME/box style/box pink/` (HQ reference `trial-version/Trial HQ/boxpink-HQ-16x9.mp4`).

- 2026-11-12 — **Lip-sync standard v8 (Teng approved, all assets):** new `mouth-mid` (v6 mouth a little wider) for every "a"; talking never uses Smile B, tongue-out l or the wide ah. Table in `character/library/README.md`.

- 2026-11-12 — **Lip-sync v2:** `tools/eleven_tts_timestamps.py` (ElevenLabs /with-timestamps → voice.wav + chars.json, exact char times) and `tools/taglish_lipsync.py` v2 (digraphs ng/sh/ch/ts/th, silent English e, RMS silence gate per frame, soft mid "a" with wide ah only when loud, 0.05 s visual lead). Full write-up: LIPSYNC-PIPELINE.md.

- 2026-11-12 — **Lip-sync rule (Teng):** every word follows its letters in order and the mouth closes at the word end. Tool `tools/taglish_lipsync.py` (whisper word times → library mouths); replaces Rhubarb for Taglish. Test with a solo render (only Chavz, voice only).

- 2026-11-12 — **Character library** `character/library/` (Higgsfield: 22 poses, 9 mouths, 4 eyes, turnaround; bg removed; 105 credits) + **Rhubarb Lip Sync** for real lip-sync from the voice audio. Tool `tools/cutout_white.py` (free white-bg cut-out, keeps floor shadows).

- 2026-11-12 — `screencast` renamed **`spriteoriginalcharacter`**: the 001 film source moved from `lemo/templates/living-screencast/` to `CHAVZ STYLE THEME/spriteoriginalcharacter/template/`, and `square head/` moved inside it (square head = the original + the square head).

- 2026-11-12 — **`CHAVZ STYLE THEME/`** = our own styles: `square head` (moved from `lemo/styles-ready/chavzsquare/`) and **`box violet`** (new: STYLE.md + template from the Mahal trial, `F:\dante\CLAUDE\chavzloop\trial-boxviolet-mahal\`). Short names `squarehead`, `boxviolet`; the old Lemo name is not used for ours.

- 2026-11-12 — **Brand style rule** `brand/BRAND-STYLE.md` (Teng's own: violet/white/yellow/black, gold border on hero words like the square head, violet captions with yellow word chip). Rule: fixes as screenshots, render only on his OK.

- 2026-11-11 — chavzloop-002 (Part 2) on Instagram `chavz_official` — https://www.instagram.com/reel/DfoA1TfNcHM/.
  Both videos now on FB + IG; TikTok and YouTube wait for accounts.

- 2026-11-11 — **First Instagram post:** chavzloop-001 on `chavz_official` — https://www.instagram.com/reel/Dfn_uILtJcM/
  (HQ, cover, AI label ON). Instagram guide is now proven (`skills/chavzmanager/references/posting-instagram.md`).

- 2026-11-11 — **Posting guides for Instagram, TikTok and YouTube Shorts** (DRAFT, not proven yet) in
  `skills/chavzmanager/references/posting-{instagram,tiktok,youtube}.md`; 001 and 002 upload packs now have a caption
  for each platform. Still needed from Teng: create the TikTok account and the YouTube channel.

- 2026-11-11 — Teng installed **Ponytail** (plugin) and **SkillSpector** (security scanner). First offline scan of our 3 skills: `security/skillspector-2026-11-11/` (2 SAFE, chavzvideo CAUTION, reviewed — no real danger).

- 2026-11-11 — Installed Anthropic's official plugin **claude-md-management** (audit CLAUDE.md / SPRITEBRAIN rules; `/revise-claude-md` end-of-session lessons; both change files only after Teng's OK). First audit of SPRITEBRAIN: next session.

- 2026-11-11 — **New house style `chavzsquare`** (Teng: "I want it to be like that in every video"): `CHAVZ STYLE THEME/spriteoriginalcharacter/square head/` — super-detailed `STYLE.md` (screens, camera, sprite, square-head section on the beat, red lining, captions/labels, loop ending, sound, build, checks, how to make a new one, lessons), `template/` (002 v2 code), square-head test. Default in `/chavzvideo`.

- 2026-11-11 — chavzloop-002 approved (first video made with the 3 merged skills + the doable-check/test-first rule). Lessons in chavzvideo build-notes: numbers as English words in the voice text; keep the sprite off elements near the top of the monitor.

- 2026-11-11 — **Skills merged 7 → 3:** `chavzscript` (+ topic research from the chavz-researcher agent + reel script rules), `chavzvideo` (chavzloop + chavz-reel + chavz-showcase as loop / reel / showcase modes; all their references and scripts), `chavzmanager` (chavznext + chavzsocialmediamanager). Old skills backed up in `skills/_old-before-merge-2026-11-11/`.

- 2026-11-11 — New skill `chavzscript`: fresh scripts only (no voice, no video), Teng's writing order, saved to the lineup as 📝 script ready; batch mode for the 66 style scripts.

- 2026-11-11 — Added outside skill `humanizer` (MIT) with a Taglish note on top. Script order (Teng): English draft → humanizer → translate to Taglish → quick final check → `social` hook + loop rule.

- 2026-11-11 — Upload queue: `FOR UPLOAD/` + `UPLOADED VIDEOS/<ACCOUNT>/<PLATFORM>/`, tracker `tools/upload_report.py`, and a session-start hook (in the user's Claude settings) that reports videos waiting for approval or not yet on every platform. 001: Facebook ✅, Instagram / TikTok / YouTube ❌.

- 2026-11-11 — New skill `chavzsocialmediamanager` (posting, numbers report, calendar, comment replies, monetization progress; Facebook Chavz only; Teng approves everything) + `social/` folder.

- 2026-11-11 — Added outside skill `social` (marketingskills, MIT) with Chavz house rules on top, and `edit-anatomy.md` into chavzloop references. Checked the '16 Claude skills' list: only these were worth adding; details in memory `outside-skills-checked`.

- 2026-11-11 — 001 reposted in HQ with `cover.png` as thumbnail. Claude can upload big files itself (9 MB pieces joined in the page) and FB web DOES have a cover upload (Cover button on the uploaded-media tile) — steps in the chavzloop skill.

- 2026-11-11 — **Output quality rule:** every video gets an HQ master (`NNN-HQ.mp4`, ~12 Mbps, TV range, BT.709) made by `film/tools/fbmaster.sh`; that is the file to post. The 1.2 Mbps upload of 001 looked like 480p on Facebook.

- 2026-11-11 — chavzloop-001 posted on the Chavz Facebook page (first Reel). Upload pack + cover in its project folder. Lesson: FB web upload via Claude in Chrome needs a file under 10 MB (2-pass x264 ~1180k) and can't set a custom cover.

- 2026-11-11 — SPRITEBRAIN created: character (master, approved kit, outfits, 4 poses, small sprite set), voice,
  brand, grades, templates, Lemo template + character rule, tools, chavzloop-001, skill backups.
- 2026-11-11 — Plan + tracker for ready-made templates of all 66 styles (`lemo/styles-ready/STYLES-READY.md`); screencast = ready.
- 2026-11-11 — Naming rule `<skill>-<NNN>-<style>`; 001 renamed `chavzloop-001-screencast`; `lemo/STYLE-SHORT-NAMES.md`; new `chavznext` skill (the lineup).
- 2026-11-11 — Added `next-videos/` lineup; first entry 002 = Part 2 of chavzloop-001.
- 2026-11-11 — Added `how-we-make-it/` (step-by-step guide, PDF + text) for when someone asks how we do it.
