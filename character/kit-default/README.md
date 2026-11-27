# CHAVZ talking kit: Higgsfield version

Built 2026-11-07 from `_chavz-kit/character/chavz-fullbody-master.png` (Higgsfield 2160x3840 cutout, SHA-256 12c0f55a...).
**Approved by the user on 2026-11-07 as the CHAVZ talking kit for new videos.** The old kit in `_chavz-kit/character/` is untouched, still works, and is the backup.

## Use it

Same contract as the old kit, so the reel scripts work unchanged. Add `--kit`:

```
python make_talk.py <voice> <seconds> <out.mp4> --words <voice.whisper.json> --kit F:/dante/CLAUDE/herk-edit-kit/video-projects/_chavz-kit-higgsfield
```

## Files

- `character/base.png`: 840x1440 frame, master scaled to the old character's height and position (`placement.json`). Rest pose = the Higgsfield art.
- `character/blink.png`: eyelids closed inside the lenses only; the glasses rim comes from the base.
- `character/swaps/{closed,small,open,wide,round}.png`: 840x840 lower-face swaps pasted at (0,130), with one shared feathered mask and skin matched to the base.
- `character/source/`: `head-ref.png` (2048 crop of the master) and the Magnific Nano Banana 2.1 edits it was made from. `*-v1-grin` and `*-v1-pucker` are the rejected first takes (too big).
- `character/make_base.py`: rebuilds `base.png` and `head-ref.png` from the master. `build_kit.py`: rebuilds swaps and blink from `source/`. Run them with a Python that has scipy (for example `CHAVZ_PHASE1B/venv`).
- `preview/`: test against the chavz-official-intro narration. `compare-old-left-vs-higgsfield-right.mp4` puts the two kits side by side.

## Cost

8 edits at 65 Magnific credits = 520 credits (6 first takes + 2 softer retakes). No Higgsfield credits; there is no Higgsfield connector.
No `fv` shape: `make_talk.py` replaces it with `small`, as in the old kit.
