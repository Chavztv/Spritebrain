# Chavz character library (made 2026-11-12)

Generated once, reused in every video. All from Teng's approved Chavz (black zip jacket, white tee, black pants,
white sneakers, round glasses), made on **Higgsfield Nano Banana 2.1** at 2k from
`../master/master-on-white.jpg` (poses) and `../kit-default/character/base.png` (faces), cut out with
**Higgsfield Image Background Remover** (transparent PNG). Originals, prompts and job lists:
`../_library-2026-11-12/` (`jobs.tsv`, `run.sh`, `bgremove.sh`, `raw/`). Cost: 70 + 35 Higgsfield credits.

## poses/ — 22 body-language poses (full body, trimmed, transparent)
| File | Use it for |
|---|---|
| heart | emotional lines ("mahal kita") |
| explain | "ito ang…", teaching, talking with open arms |
| thinking | questions, "akala ko…" |
| shrug | "ewan", unsure |
| counting | lists, numbers |
| present-left / present-right | showing something on screen to that side |
| point-up | an idea, "ito!" |
| point-you | talking to the viewer |
| wave | hello / bye |
| laugh | jokes, light moments |
| surprised | wow, shock |
| facepalm | mistakes, "hay naku" |
| sad | soft, emotional |
| arms-crossed | confident, final word |
| walk / run | moving across the screen (side view, facing right; mirror for left) |
| sit | calm talk |
| phone / laptop | tech, apps, typing |
| eat | food, "kumain ka na ba?" |
| jump | celebration, transitions |

## faces/ — 13 face states, all the SAME canvas (1194×2048) and pose, so they line up exactly
**Lip-sync standard = v8 (Teng approved 2026-11-12) — use it for ALL Chavz videos and assets.**
Mouth timing comes from `tools/taglish_lipsync.py` (letter by letter, see that file); frames from
`tools/build_talk_frames.py character/library <film>/chavz2`. Rhubarb is no longer used.

| File | Used for | In talking? |
|---|---|---|
| mouth-rest | silence, word ends, pauses (audio gate) | yes |
| mouth-mbp | M, B, P (lips pressed) | yes |
| mouth-small | e, i, y, s, z, l, ng, sh, ch, ts, th, other consonants | yes |
| mouth-mid | **every "a"** — the v6 mouth opened a little wider (local warp, Teng's pick "A") | yes |
| mouth-oh | o | yes |
| mouth-oo | u, w | yes |
| mouth-fv | f, v | yes |
| mouth-ee | Teng's real smile (Smile B) — **smile moments only, never while talking** (looked like smiling) | no |
| mouth-ah | wide open — **off** (looked like screaming); only with `--loud-db` | no |
| mouth-l | tongue out — **never** (looked wrong) | no |

Rejected tries are in `../_rejected/` (README there says why).

Eyes: eyes-blink, eyes-left, eyes-right, eyes-wide (mouth closed).

## turnaround/
`turnaround-sheet.png` — front, ¾ left, side left, back, side right, ¾ right (Higgsfield 3D Jutsu Angles).
