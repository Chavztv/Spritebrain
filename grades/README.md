# Chavz brand grades

Original 33-point `.cube` LUTs made in code by `make_grades.py`. They load in DaVinci Resolve, Premiere, CapCut and most editors that accept `.cube` files.

| Look | Feel | Status |
| --- | --- | --- |
| `chavz-gold` | Honey-warm highlights, slightly cool blacks, gentle contrast, skin protected | Chosen by the user, 2026-11-05 |
| `chavz-kape` | Coffee tones, matte blacks, calmer colour. White windows turn grey | Alternative |
| `chavz-signal` | Punchy teal and orange. Skin runs hot | Alternative |

Apply it to a finished render, from the project folder, then rerun the lip-sync gate on the new file:

```powershell
ffmpeg -y -i renders\draft-v1.mp4 -vf "scale=in_color_matrix=bt709:out_color_matrix=bt709,format=gbrp,lut3d=../_chavz-kit/grades/chavz-gold.cube,scale=in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -crf 15 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart renders\draft-v2.mp4
```

Keep the two `scale` steps: without them the colours can shift. Tuned on the cream Living Screencast look. Check it on real camera footage before using it there.
