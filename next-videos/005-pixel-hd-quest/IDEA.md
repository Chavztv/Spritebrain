# 005 — "Ang quest: gawing HD ang reel"
Status: 📝 script approved (2026-11-11) — waiting for Teng to pick it for production
Type: loop
Style: pixel (16-bit Pixel RPG)
Source link: none (our own topic)

## Why
Every creator hits this: the upload looks blurry. We fixed it for real on 001, and the fix is simple to explain as
levels of a quest.

## Doable check ✅
- We did it ourselves (2026-11-11): the first 001 upload (a 1.2 Mbps copy) looked like 480p on Facebook; the HQ master
  (`chavzloop-001-HQ.mp4`, 2-pass H.264 ~12 Mbps, TV range, BT.709 tags) was reposted and Teng confirmed "looks good".
- Tool: `film/tools/fbmaster.sh` (ffmpeg), in the chavzvideo skill.
- "Facebook recompresses every upload" — what we saw; keep the line about our upload, not about Facebook's internals.

## Test plan
1. Run `fbmaster.sh` on a short clip → `ffprobe` shows ~12 Mbps, bt709, tv range (screenshot).
2. Side-by-side crop: low-bitrate copy vs HQ master (image).
3. Screenshot of the live HQ 001 Reel playing sharp (https://www.facebook.com/reel/3007737222925336/).
Save in `proof\`.

## Notes
Cost: voice ≈ 830 credits. The before/after can reuse 001's comparison crops.
