# 007 — "Unahin mo 'tong tatlo" (3 official Claude Code plugins)
Status: 📝 script ready — waiting for Teng
Type: loop
Style: chavzsquare (house style). Alternates: `hologram` (scan each plugin like specs), `keynote` (launch-film for 3 tools)
Source link: Facebook Reel (idea only; not credited in the video or caption) — `F:\dante\CLAUDE\chavzloop\source\007\`

## Why
The source Reel pushes "5 plugins" — most of its claims don't hold up (see below) and it ends with comment bait.
Ours keeps only what Anthropic itself ships, so every line can be proven, and it links to our own story
(CLAUDE.md memory = Part 2, skills = our 3 skills).

## Source claims checked (2026-11-11)
| Claim | Verdict |
|---|---|
| OmniRoute: 237 providers, 90 free, 1.6B free tokens, switches model when the limit hits | Exists (cheaper-inference/OmniRoute) but numbers already changed (375 providers) and it moves you to **other companies' models** — not Claude. Dropped |
| Claude Mem: memory across sessions | Real (thedotmack/claude-mem, community). Not used — we tell the official memory tool instead |
| Headroom: same answers, fewer tokens | Several unrelated projects with that name; savings are their own claims. Dropped |
| Claude Code Setup: official Anthropic plugin, scans the codebase, names missing hooks/skills/MCP servers | ✅ True — `anthropics/claude-plugins-official/plugins/claude-code-setup`, read-only |
| Task Observer: learns from corrections, rewrites skills | Tiny/unclear repos (0–1 stars). Dropped |
| "Comment Claude and I'll send every link" | Comment bait — never used |

## Doable check ✅ (official sources)
- `claude-code-setup` — README: scans the codebase and recommends the top 1–2 automations per category (MCP servers,
  skills, hooks, subagents, slash commands); **read-only, doesn't modify files**.
- `claude-md-management` — README: `claude-md-improver` audits CLAUDE.md against the current project; `/revise-claude-md`
  captures session learnings into CLAUDE.md.
- `skill-creator` — README: create new skills, improve existing ones, run evals / benchmark them.
- All three are in Anthropic's official plugin repo `anthropics/claude-plugins-official`; installed from Claude Code's
  `/plugin` menu. We have Claude Code on Teng's PC; free.

## Test plan (run before any paid step)
1. In Claude Code: open `/plugin`, find the official marketplace, install `claude-code-setup` (screenshot of "installed"
   and of the exact install command it uses — use that wording on screen).
2. Open a session in `I:\SPRITEBRAIN\`, say "recommend automations for this project" → screenshot of the recommendations;
   confirm no file changed (`git -C I:/SPRITEBRAIN status` clean).
3. Install `claude-md-management`; say "audit my CLAUDE.md files" → screenshot; run `/revise-claude-md` at the end →
   screenshot of the suggested learning (accept or skip).
4. Install `skill-creator`; ask it to draft a tiny test skill and to run its eval on an existing skill → screenshots.
5. Confirm "libre" (no paid tier needed) and "isang command lang" (one install command each). If any line fails,
   fix the script with Teng before the voice.
Save all screenshots in `proof\`.

## Notes
- Cost: voice ≈ 730 ElevenLabs credits for ~50 s. No new poses.
- Numbers in the voice text are words; "CLAUDE dot M D" is spelled for the voice.
- Square-head section: lines 5–8 (CLAUDE.md + Skill Creator scenes).

## Test results
- 2026-11-11: `claude-md-management` added to Teng's settings (official marketplace); files read first: plain instructions, edits only after approval. Loads at the next session; run test step 3 (audit + /revise-claude-md) then.
