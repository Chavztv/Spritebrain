# Realism Content - clip prompt builder used for realism-001-deadline.
# Run in the /short-drama episode folder (beside plan.json) in the Higgsfield sandbox: python3 build_prompts.py
# Per episode: change the light blocks, voices, shot lists (P[1], P[2], P[3]) and quoted lines. Keep STY, LOOK,
# LANG, RESTR, BG exactly - they are the realism look and the "no music / no extra words" safety.
import json, os, subprocess
p = json.load(open('plan.json'))


def lines(n):
    out = subprocess.run(['python3', os.environ['HF_WORKFLOWS'] + '/short-drama/scripts/check.py', 'lines', 'plan.json', str(n)],
                         capture_output=True, text=True).stdout
    return "\n".join(l for l in out.splitlines() if l.startswith('Image reference') or l.startswith('Continuity'))


STY = "Realism cinematic, real skin with pores and small marks, natural eyes, people and set lit only by this place's named sources: "
LOOK = "Framed on the rule of thirds, with a light anamorphic lens character: softly oval out-of-focus highlights in the background, and a fine 35mm film grain."
NIGHT = "the monitor on the desk, its glow falling across the faces from the front, the small desk lamp a pool of light on the desk, the shelves and the door side of the room dark; low-key contrast; rain streaking the tall window."
STREET = "the single lit window high in the apartment block and the streetlight at screen right, its cone full of falling rain, the parked cars and the far sidewalk dark; hard contrast; heavy rain in the air."
DAWN = "the tall window at screen right, low sunrise light falling across the room and the faces from the side, the desk and shelves softly lit; soft contrast, golden warm palette; clear still air."
LANG = "All speech is in Tagalog. Only the words inside double quotation marks are ever spoken aloud; every voice direction and every other word of this text stays silent."
RESTR = """Restrictions:
- No music of any kind: no score, no soundtrack, no background music, no melody, no drone, no pad, no sting, no swell.
- No added sound effects: no whoosh, no boom, no impact hit, no riser.
- Only diegetic sound: the characters' voices and the natural sounds of this place.
- No words but the quoted lines, each only inside its own Audio window; outside them no one on screen speaks, whispers or mouths a word."""
BG = "- Background people never copy the face or hair of any image reference; each referenced character appears once, as themselves."
DV = "a man's voice, warm calm baritone, Filipino accent, confident and easy"
HV = "a woman's voice, bright and expressive, Filipino accent, quick when scared"
P = {}
P[1] = "\n".join(["STRICT RULE: Absolutely no music, only diegetic sounds; no one speaks.", STY + STREET, LOOK, lines(1),
    "In frame only: the empty rainy street and two passers-by under black umbrellas far down the sidewalk. Parked cars along the near left curb, the streetlight at screen right, the apartment block rising in the far background. Eyelines never at the camera.",
    "Opening: rain already pouring; the two passers-by mid-stride far down the sidewalk, walking away.",
    "No one speaks in this clip.",
    "Pace: ominous and building; every shot opens in motion.",
    "S1 0.0-2.5s · full, low from the wet sidewalk, slow crane up · rain sheets down the street and bounces off the parked cars near left; two passers-by under black umbrellas hurry away far down the sidewalk; lightning flashes across the sky at 1.4s, thunder rolls from 1.6s.",
    "S2 2.5-5.0s · medium_wide, from the street below, slightly low, slow push-in through the rain · the single glowing window high in the dark apartment block grows larger, rain streaking past the lens; the dark windows around it.",
    "No speech in S1, S2.", RESTR + "\n" + BG])
P[2] = "\n".join(["STRICT RULE: Absolutely no music, only diegetic sounds.", STY + NIGHT, LOOK, lines(2),
    "In frame only: Dante and Heidi. The desk with the monitor at screen left, middle; the door in the far background, screen right; the wooden chair beside the desk, screen right. Dante seated at the desk in the middle ground, the glasses on his face; Heidi first in the far doorway about four steps from him, the laptop held to her chest, later on the wooden chair an arm's length from him. Eyelines never at the camera.",
    "Opening: Dante seated, typing at the desk; the door shut in the far background.",
    "Heidi speaks aloud 3 times between 2.9s and 20.4s and never again; silent before 2.9s and from 20.4s to the end.",
    "Dante speaks aloud 3 times between 6.4s and 22.4s and never again; silent before 6.4s and from 22.4s to the end.",
    "Heidi is out to save her lost video before morning; once Dante agrees she trusts him completely, with tenacity.",
    "Dante is out to rescue Heidi's deadline; once he hears it is tomorrow he decides to build it all again tonight, with zeal.",
    "Pace: urgent, then magical; every shot opens in motion, a beat only where a line lands.",
    "S1 0.0-1.2s · medium_wide, from behind the desk corner, eye level, slow push-in · Dante types at the desk in the middle, his face lit by the monitor; the shut door soft in the far background right; rain on the window behind the desk.",
    "S2 1.2-2.8s · full, from beside the desk toward the door, slightly low, slow push-in · thunder cracks at 1.3s; the door swings open hard at 1.5s and Heidi stands soaked in the far doorway, the laptop pressed to her chest with both arms; lightning flares behind her at 1.9s; Dante soft in the near left foreground, turning his head toward her.",
    "S3 2.8-5.8s · close, cut at the collarbones, three-quarter from the desk side, slightly high, handheld · Heidi takes one stride into the room, rainwater dripping from her long wet hair, arms locked around the laptop; her voice begins at 2.9s and ends at 5.8s; her look passing left of the lens, level; only the dark hallway behind her.",
    "S4 5.8-7.3s · medium, three-quarter from the front, eye level, slow push-in · Dante turns his chair toward her and pushes his glasses up with one finger; his voice begins at 6.4s; his look passing right of the lens, level; the glowing monitor soft behind him.",
    "S5 7.3-8.6s · close, cut at the collarbones, three-quarter from the desk side, slightly high · Heidi's arms tighten around the laptop, her eyes on Dante; her voice begins at 7.4s; her look passing left of the lens, level.",
    "S6 8.6-9.8s · medium, from the side of the desk, eye level · Dante laces his fingers and cracks his knuckles, a grin spreading; Heidi soft in the far right background by the door.",
    "S7 9.8-12.2s · close, cut at the collarbones, three-quarter from the front, slightly low, slow push-in · Dante leans forward in the chair toward Heidi; his voice begins at 9.9s and ends at 12.0s; his look passing right of the lens, level; the monitor glow behind him.",
    "S8 12.2-14.0s · close, cut at the collarbones, three-quarter from the desk side, eye level, slow push-in · Heidi lowers the laptop from her chest, her eyes still on Dante; the dark doorway behind her.",
    "S9 14.0-15.5s · medium, from the window side, eye level · Heidi sits on the wooden chair beside the desk, a towel around her shoulders, the laptop held flat in both hands, an arm's length from Dante; Dante turns back to the monitor, one finger rising over the keyboard.",
    "S10 15.5-16.5s · insert, from above the keyboard, high, static · his finger taps one key at 16.0s.",
    "S11 16.5-19.0s · full, from behind the two chairs, low, slow crane up · at 16.6s light bursts out of the monitor and glowing timelines, floating storyboard frames and voice waveforms swirl out into the room in slow motion, circling Dante and Heidi and lighting the shelves and the window.",
    "S12 19.0-20.5s · close, cut at the collarbones, three-quarter from the front, slightly low, slow push-in · Heidi's jaw drops, her eyes following the swirling light above her; her voice begins at 19.4s; her look going up and left of the lens.",
    "S13 20.5-22.6s · close, cut at the collarbones, three-quarter from the front, slightly low, slow push-in · Dante leans back in his chair, the light orbiting behind him; his voice begins at 20.7s and ends at 22.4s; his look passing right of the lens, level.",
    "S14 22.6-24.6s · medium, from the window side, eye level, slow push-in · the night races by: the round wall clock's hands spin fast in the background and scenes flicker across the monitor while the rain on the window thins to a few drops; Dante types in the middle.",
    "S15 24.6-25.8s · close, cut at the collarbones, profile from the desk side, slightly high · Heidi's eyes slowly close, her head resting against the chair back; the shelves soft behind her.",
    "S16 25.8-27.0s · close, cut at the collarbones, three-quarter from the monitor side, eye level · Dante types on, the screen glow on his glasses, a small smile; Heidi soft and asleep in the right background.",
    LANG,
    f'S3 (2.9-5.8s) Heidi to Dante, {HV}, urgent and pleading: "Dante! Tulungan mo ako... nawala \'yung buong video ko!"',
    f'S4 (6.4-7.2s) Dante to Heidi, {DV}, calm and focused: "Kailan deadline?"',
    'S5 (7.4-8.5s) Heidi to Dante, small and shaky: "...Bukas ng umaga."',
    'S7 (9.9-12.0s) Dante to Heidi, warm and certain: "Upo ka. Gagawa tayo ng bago."',
    'S12 (19.4-20.4s) Heidi to Dante, hushed with wonder: "Ano \'yan...?"',
    'S13 (20.7-22.4s) Dante to Heidi, proud and playful: "Ang secret weapon ko."',
    "No speech in S1, S2, S6, S8, S9, S10, S11, S14, S15, S16.", RESTR])
P[3] = "\n".join(["STRICT RULE: Absolutely no music, only diegetic sounds.", STY + DAWN, LOOK, lines(3),
    "In frame only: Dante and Heidi. The desk with the monitor at screen left, the tall window at screen right; Dante seated at the desk, middle left, holding a coffee mug; Heidi on the wooden chair, middle right, an arm's length from him, under a plaid blanket. Eyelines never at the camera, except Dante's final look into the lens in S4 and S5.",
    "Opening: Heidi stirring awake on the wooden chair under the blanket; Dante seated at the desk with the coffee mug, an arm's length away.",
    "Heidi speaks aloud 1 time between 2.2s and 4.0s and never again; silent before 2.2s and from 4.0s to the end.",
    "Dante speaks aloud 1 time between 6.0s and 8.2s and never again; silent before 6.0s and from 8.2s to the end.",
    "Heidi is out to understand how it was done; once she sees the finished video she lights up, with excitement.",
    "Dante is out to land the night's win; once she asks he answers us all, with willpower.",
    "Pace: warm and triumphant; every shot opens in motion.",
    "S1 0.0-1.8s · medium_wide, from the door side, eye level, slow push-in · golden sunrise floods through the window; Heidi on the wooden chair at the right stirs awake under a plaid blanket; Dante at the desk on the left holds a coffee mug; the monitor plays her finished video.",
    "S2 1.8-4.2s · close, cut at the collarbones, three-quarter from the desk side, slightly low · Heidi sits up, her eyes going from the glowing monitor to Dante; her voice begins at 2.2s and ends at 4.0s; her look passing left of the lens, level; the sunlit window behind her.",
    "S3 4.2-5.6s · medium, three-quarter from the window side, eye level · Dante sips from the coffee mug, then lowers it; Heidi soft in the right foreground.",
    "S4 5.6-8.4s · close, cut at the collarbones, from the front, eye level, slow push-in · Dante turns his head to the lens with a small smile, the sunrise on his glasses; his voice begins at 6.0s and ends at 8.2s; the shelves soft behind him.",
    "S5 8.4-11.0s · close, cut at the collarbones, from the front, eye level, slow push-in · Dante's smile widens and he gives one slow nod into the lens; the warm room soft behind him.",
    LANG,
    f'S2 (2.2-4.0s) Heidi to Dante, {HV}, amazed and soft: "Paano mo... nagawa \'to?"',
    f'S4 (6.0-8.2s) Dante to Heidi, {DV}, easy and confident: "Walang imposible... basta may AI."',
    "No speech in S1, S3, S5.", RESTR])
for c in p['clips']:
    c['prompt'] = P[c['n']]
json.dump(p, open('plan.json', 'w'), indent=1, ensure_ascii=False)
print({n: len(v) for n, v in P.items()})
