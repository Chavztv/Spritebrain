# CHAVZ talking kit: Higgsfield + outfit "LA Dodgers blue hoodie + light jeans"

Built 2026-11-07 (Option A from the outfit audit). **Approved by the user on 2026-11-07 as a CHAVZ talking kit for new videos.** Review video: `../_chavz-outfit-kits-review/compare-ny-la-varsity.mp4`.

The head is the approved Higgsfield head (from `_chavz-kit/character/chavz-fullbody-master.png`), pasted onto the body from
`F:/dante/CLAUDE/herk-edit-kit/Outfitchoices/LA Dogers.png`. Head pixels in `base.png` are identical to the approved kit's `base.png`
(checked: 100%, max diff 0), so the approved mouth swaps and blink fit exactly. The outfit image's own redrawn hair and face are not used.

## Use it

```
python make_talk.py <voice> <seconds> <out.mp4> --words <voice.whisper.json> --kit F:/dante/CLAUDE/herk-edit-kit/video-projects/_chavz-kit-higgsfield-la-dodgers
```

## Files

- `character/master-outfit.png`: 2160x3840 full-res cutout (approved head + outfit body).
- `character/base.png`, `blink.png`: 840x1440, same placement as the approved kit (`placement.json`). Blink = approved eyelids on this base, so the outfit stays on during blinks.
- `character/swaps/*.png`: the approved swaps with the mask clipped at the jawline (it used to reach ~16% below the chin and paint the old black collar).
- `character/head-mask.png`: which pixels came from the approved head (white) vs the outfit (black).
- `character/build_outfit_kit.py`: rebuilds everything here. Reads only the outfit PNG, the master and the approved kit. Needs scipy (`CHAVZ_PHASE1B/venv`).
- `preview/talk-la-dodgers.mp4`: silent 37 s test on the chavz-official-intro narration (same mouth timing as the approved kit's preview).

## Cost

0 credits. Local Python only. The approved kit `_chavz-kit-higgsfield/` and all scripts are unchanged.
