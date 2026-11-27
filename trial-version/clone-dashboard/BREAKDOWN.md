# 008 — breakdown of the source reel (ideas only)

Source: Facebook reel, `source\008\` (source.mp4, transcript.txt, words.json, contact.jpg).
54 s, 9:16, English, 227 words ≈ 4.2 words/s (fast, YouTube-creator pace).
Topic: Claude Code "mods", "3 best ways to use them".

## Beats
| Time | Beat |
|---|---|
| 0–4.5 | Hook: "Claude just got its biggest update ever, but people still don't know how to use it" |
| 4.6–8.4 | "This is called mods", plus a list card: 1 sessions that talk · 2 cheaper model picks · 3 your own dashboard |
| 8.4–23.6 | #1: Claude sessions talking to each other (finding clients, writing cold emails, a manager session) |
| 23.7–35.9 | #2: a mod that auto-picks the cheapest model (Haiku $ / Sonnet $$ / Opus $$$) |
| 36.1–45.8 | #3: your own Claude dashboard (to-do list, emails to answer, content on open) |
| 45.9–53.4 | "tons of options" + comment bait ("comment FREE and I'll send the link") |

## Look
- Talking head cut with black graphic cards: bold white type, green accent word, small UI mock-ups.
- Single-word captions in the middle; punch-ins on the face; the speaker sits in a small window under the cards.

## Claim check (doable-check rule)
| Claim | Verdict |
|---|---|
| Mods exist in Claude | ✅ This Claude app has a "make a mod" tool (plugin-authoring skill): panels beside the chat, status line, toasts, slash commands, hooks. Anthropic's public mods page returned 404, so no doc quote. |
| #3 Your own dashboard | ✅ **Doable and testable by us**: a mod pane beside the chat. We can build our own (e.g. the Chavz lineup + upload report) and show it for real. |
| #1 Sessions talking to each other | ⚠️ The Claude app can start and message other sessions, but that isn't shown to be a mod. Drop, or say it plainly as a separate app feature. |
| #2 Mod auto-picks the cheapest model | ❌ Not supported by anything we can check. Drop. |
| "Biggest update ever" | ❌ Hype. Drop. |
| "Comment FREE" ending | ❌ Comment bait: house rule. Drop. |

## Keep / change / drop
- **Keep:** the idea "mods let you change Claude itself" and the dashboard payoff.
- **Change:** make it OUR test: "we built our own Chavz dashboard mod" (lineup + upload report beside the chat), shown for real in the screen world.
- **Drop:** cost-model claim, hype, comment bait, the source's words.

## Test plan (before any paid step)
1. Build a small mod with the plugin-authoring skill: a pane that shows `I:\SPRITEBRAIN\next-videos\LINEUP.md` (next video) and the upload report (✅/❌ per platform).
2. Open it in the Claude app and take screenshots: `proof\`.
3. Only if it works does the script say "ginawa namin / tinest namin".
