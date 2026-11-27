# 006 — "Loop 101"
Status: 📝 script approved (2026-11-11) — waiting for Teng to pick it for production
Type: loop
Style: chalk (Chalkboard — a short lesson)
Source link: none (our own topic)

## Why
The loop is our signature. A clean lesson on how it works teaches viewers something real and shows off our own reels.

## Doable check ✅
- We did it ourselves on 001 (2026-11-11): the last jump lands back in his body at frame 0; the script's last line
  ("…kasi—") runs into the first; the voice was levelled phrase by phrase so the end matches the start; `loopcheck.py`
  passed (0.49–0.56 / 255, limit 1.0).
- Tools: `chavzvideo\scripts\loopcheck.py`, 001's `mix.py` levelling.

## Test plan
1. Run `loopcheck.py` on `chavzloop-001-HQ.mp4` → LOOP PASS (screenshot).
2. Grab 001's first and last frames side by side (image).
3. Loudness of the first and last line (measure) → within ~1 dB.
Save in `proof\`.

## Notes
Cost: voice ≈ 830 credits. Chalkboard style: Latin text only here (no CJK needed).
