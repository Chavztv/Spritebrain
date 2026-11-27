# Realism Content — prompt recipe (the blocks that made the look)

Every clip prompt = these blocks, in this order (built by `template/build_prompts.py`):

1. **Strict rule line:** `STRICT RULE: Absolutely no music, only diegetic sounds.` (+ `no one speaks` for a silent clip)
2. **Style + light (STY + location light):**
   `Realism cinematic, real skin with pores and small marks, natural eyes, people and set lit only by this place's named sources: ` + one light block:
   - **Night room:** the monitor on the desk, its glow falling across the faces from the front, the small desk lamp a
     pool of light on the desk, the shelves and the door side of the room dark; low-key contrast; rain streaking the tall window.
   - **Night street:** the single lit window high in the apartment block and the streetlight at screen right, its
     cone full of falling rain, the parked cars and the far sidewalk dark; hard contrast; heavy rain in the air.
   - **Dawn room:** the tall window at screen right, low sunrise light falling across the room and the faces from the
     side, the desk and shelves softly lit; soft contrast, golden warm palette; clear still air.
3. **Lens (LOOK):** `Framed on the rule of thirds, with a light anamorphic lens character: softly oval out-of-focus highlights in the background, and a fine 35mm film grain.`
4. **Image references / continuity** lines from `check.py lines plan.json <n>`.
5. **In frame only:** who and what is in the clip, where each stands, what they hold. End with
   `Eyelines never at the camera.` (except the final lens look).
6. **Opening:** the first frame's state.
7. **Who speaks how many times and when:** `Heidi speaks aloud 3 times between 2.9s and 20.4s and never again; silent before 2.9s and from 20.4s to the end.`
8. **Each character's want:** `Heidi is out to save her lost video before morning; once Dante agrees she trusts him completely, with tenacity.`
9. **Pace:** `urgent, then magical; every shot opens in motion, a beat only where a line lands.`
10. **Shot list:** `S<n> <start>-<end>s · <size>, <angle>, <height>, <camera move> · <action>; her voice begins at X s and ends at Y s; her look passing left of the lens, level; <background>.`
    Sizes used: full, medium_wide, medium, close "cut at the collarbones", insert. One action per shot.
11. **Language:** `All speech is in Tagalog. Only the words inside double quotation marks are ever spoken aloud; every voice direction and every other word of this text stays silent.`
12. **Lines:** `S3 (2.9-5.8s) Heidi to Dante, a woman's voice, bright and expressive, Filipino accent, quick when scared, urgent and pleading: "Dante! Tulungan mo ako... nawala 'yung buong video ko!"`
13. `No speech in S1, S2, …`
14. **Restrictions** (no music, no SFX, only diegetic sound, no words outside the windows) +
    `Background people never copy the face or hair of any image reference; each referenced character appears once, as themselves.`

Voice descriptions used:
- Dante: `a man's voice, warm calm baritone, Filipino accent, confident and easy`
- Heidi: `a woman's voice, bright and expressive, Filipino accent, quick when scared`

Magic-moment shot that worked: `at 16.6s light bursts out of the monitor and glowing timelines, floating storyboard
frames and voice waveforms swirl out into the room in slow motion, circling Dante and Heidi and lighting the shelves and the window.`
