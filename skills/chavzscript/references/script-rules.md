# Script rules (reel and showcase detail; loop rules are in SKILL.md)

Every script is saved in the lineup as `SCRIPT.md` (see SKILL.md "Save it"). For **reel** and **showcase** scripts,
also include these sections in `SCRIPT.md`:

```markdown
- **Why now:** <what happened and when, one line>
- **Length:** <word count> words, about <seconds> seconds

## Visual ideas
- <Example card or number slot for each main point>

## Sources
- <Title>: <URL>, <date>
```

Writing rules:

- **Reel:** 70 words or fewer is the safe target, and 75 is the limit (showcase: the approved length at about 2.5 words a second), unless you make an over-limit request below. Count them.
- Always Taglish, because it is the user's brand: Tagalog sentence flow with English tech words, like talking to a fellow coder. If the source, topic or a pasted script is pure English or another language, rewrite it as natural Taglish, not a word-for-word translation. Use other languages only if the user asks.
- The first line is the hook: a specific reason to stay until the end. Number lists work well, such as "top 3".
- One idea per sentence, with a clear payoff before the ending.
- **Reel / showcase:** always end with one follow-up question (loops end by running back into the hook instead) that invites viewers to answer or watch the next video. Keep it easy to answer, tied to the video, and point to a next step such as "sunod". Give the value first: it must not be a comment gate. On religion, politics or other sensitive topics, ask what topic to explain next, not what people believe.
- Spell words the way they should be spoken, because ElevenLabs reads the script literally.
- Every fact needs a real source from the last 30 days, preferably Anthropic's own pages. Never invent a feature, number or date. If it is not doable, leave it out — never hedge it (see the doable-check rule in SKILL.md).

## Link mode

Use this when the user pastes a link to another creator's content. The goal is our own better video, not a copy.

1. Find what the original says: its hook, main points, payoff and any claims. Name its exact subject. If it names a product, tool or project, that is the topic, so look it up at its source before writing.
2. Check each claim against reliable sources, preferably Anthropic's own pages. Note what is wrong, outdated or missing.
3. Find how to beat it: a stronger hook, a clearer structure, a correct or newer fact, or a more useful example.
4. Write a new script in Chavz's own words. Ideas and facts can be used, but do not copy the creator's sentences, hook wording, jokes, structure beat for beat, footage or images.

Add this section to the review file, after the sources:

    ## Original vs ours

    - **Original:** <creator, link, one-line summary>
    - **What it got right:** <short list>
    - **Wrong or missing:** <short list, with sources>
    - **Why ours is better:** <short list>

## Over-limit request

Stay at 75 words unless the extra time clearly earns its place, such as a needed step or correction that would be misleading if cut. Filler, extra examples and a longer intro do not count.

Always write the 30-second version first, under `## Script`. Then add this section:

    ## Over-limit request

    - **Length:** <word count> words, about <seconds> seconds
    - **What was added:** <exact lines or points>
    - **Why it is worth it:** <what the viewer gains>
    - **What the 30-second version loses:** <short list>

    ### Longer script

    <The exact words Chavz would say>

Set the status line to `need to review, over-limit request`. The user decides. Use about 2.5 words a second to estimate length: a 76-word ElevenLabs take ran 30.4 seconds before pauses were shortened.
