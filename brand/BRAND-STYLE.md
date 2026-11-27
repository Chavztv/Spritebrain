# Chavz brand style — colours, hero words, captions (Teng, 2026-11-12)

Teng's own rule, so our videos have **contrast and personality, not just bold and boring**. Use it on every video
(any Lemo style) unless Teng says otherwise. First used on the Mahal kino trial
(`F:\dante\CLAUDE\chavzloop\trial-kino-mahal\film\index.html`).

## Colour theme
| Role | Colour | Hex |
|---|---|---|
| Accent (bands, blocks, wipes, markers, frames, counters, square-head border) — replaces a style's red | **light violet** | `#9A8BF2` |
| Light ground, light text | **white** | `#FFFFFF` |
| Dark ground, dark text | **black** | `#111111` |
| Hero-word border, caption highlight chip | **yellow / gold** | `#FFD23F` |

Archive footage and photos are printed neutral black → white (no warm cream tint).

## Hero words get a gold border (like the square head's border)
Only the **big key words** of a scene (e.g. MAHAL, PERA, ORAS, AKO) — not every word, not small labels:
a **thin gap**, then a **thin gold line** around the letters.
- Black word → white gap. White word → black gap (so the letters stay crisp, not puffy).
- Sizes: gap ≈ 3.5 % of the font size (min 4 px), gold line ≈ 2.2 % (min 3 px).
- Code: `txt(…, { halo: true })` in the trial's `index.html`.

## Black outline on white text (Teng, 2026-11-12)
In the **box pink** look (`box style/box pink`), every word written in **white**, big or small, gets a **bold, obvious black
outline** so it pops and stays readable on light or coloured grounds.
- Size: `lineWidth = max(5 px, 7.5 % of the font size)`, round joins, drawn behind the white fill.
- **Not** on captions, and **not** on white words that already sit on a black background (useless there).
- Applies to the whole script, every scene. Code: `edge()` inside `txt()` in
  `CHAVZ STYLE THEME/box style/box pink/template/index.html` (on when the design has `edge: true`).
- Other styles: only when Teng asks (it was once wrongly added to every design and had to be taken back).

## Captions (word highlight)
- Pill: light violet, slightly see-through (`rgba(140,124,240,.9)`), rounded corners.
- Words: white, Poppins ExtraBold (OFL), lower case, 2–3 words per chunk.
- The word being spoken sits on a **yellow chip** with **black** text.
- Bottom centre, never covered by Chavz or other type.
