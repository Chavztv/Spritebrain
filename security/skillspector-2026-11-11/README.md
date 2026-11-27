# SkillSpector scan — 2026-11-11
Tool: NVIDIA SkillSpector 2.12.0, offline (`--no-llm`, no API key, nothing uploaded).
Command: `skillspector scan C:\Users\owner\.claude\skills\<skill> --no-llm --format json > report.json`
(on Windows `--output` is not supported — redirect stdout instead).

| Skill | Score | Verdict |
|---|---|---|
| chavzscript | 0 | ✅ SAFE |
| chavzmanager | 0 | ✅ SAFE |
| chavzvideo | 42 | ⚠️ CAUTION (19 medium, 0 high) — all reviewed, no real danger |

## chavzvideo findings, reviewed
- **AST4 ×10 — "subprocess call"**: our own scripts run `ffmpeg` / python with a fixed argument list (no shell). Normal for video work. OK.
- **RP1 ×7 — `npx hyperframes` without a pinned version**: real but small risk (a bad future update would run). Fix later if wanted: pin the version we use.
- **LP3 — no `allowed-tools` declared**: informational; Claude Code's own permission system still controls tools.
- **EA2 — "without asking"**: false alarm; the line is "never retry a paid generation **without asking**" (a safety rule).

Re-run after big skill changes.

## Fix applied (Teng OK, 2026-11-11)
Pinned HyperFrames to **0.7.109** (the version in `F:\dante\CLAUDE\herk-edit-kit\node_modules`, used for our reels) in all
7 lines: `npx hyperframes@0.7.109 …`. Re-scan (`spector-chavzvideo-v2.json`): score 42 → **30**, RP1 warnings gone.
Remaining = ffmpeg subprocess calls, no tool list, the "without asking" false alarm — all fine.
To update HyperFrames later: test the new version on one reel, then change the number in those 7 lines.
