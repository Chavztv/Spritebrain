# Realism Content - EDL used for realism-001-deadline (drama-work/edl/edit.py in the /short-drama edit folder).
# Change the clip times, names and cards per episode; keep card_style, pace, flash, music block as they are.
import os, sys
sys.path.insert(0, os.environ["DRAMA_SKILL_SCRIPTS"])
from edlkit import Run, save
R = "edit"
r = Run(R)
C1, C2, C3 = "c1", "c2", "c3"
card_style = dict(font="Bebas Neue", weight=400, size=150, upper=True, track=6, fill=[255, 214, 64], shadow="soft",
                  caption_font="Montserrat", caption_weight=600, caption_size=44, caption_fill=[240, 240, 240],
                  rule=["below"], rule_color=[255, 214, 64], rule_width=0.5, rule_size=4, align="left", y=0.74, shade=0.8)
segments = [
    dict(clip=C1, **{"in": r.start(C1), "out": r.dur(C1)}, note="establishing shot, whole"),
    dict(clip=C2, **{"in": r.start(C2), "out": 10.42}, note="trim air after the line"),
    dict(clip=C2, **{"in": 10.875, "out": 19.67}, note="keep the whole magic light burst (the spectacle)"),
    dict(clip=C2, **{"in": 20.17, "out": r.dur(C2)}, note="trim a silent stare; night races by"),
    dict(clip=C3, **{"in": r.start(C3), "out": 1.25}, trans="flash", note="time jump through a white flash"),
    dict(clip=C3, **{"in": 1.80, "out": 5.04}, note="trim air before her line"),
    dict(clip=C3, **{"in": 5.667, "out": 10.24}, note="ends on his look into the lens"),
]
cards = [
    dict(type="name", at=[C2, 0.3], dur=2.0, name="Dante"),
    dict(type="name", at=[C2, 4.1], dur=2.0, name="Heidi"),
    dict(type="time", at=[C3, 0.3], dur=1.8, text="Dawn", pos="high"),
]
music = [dict(file="music/edit/m1.mp3", at=0, to=["end", 0], align="start", src=0, fade_out=1.5,
              note="one cue scores the whole episode")]
edl = dict(run=R, card_style=card_style, pace="tight", ending="cut", segments=segments, cards=cards, sfx=[],
           subtitles=True, music=music,
           music_asked="Tighter cut, name cards, subtitles + music (about 4 credits) (recommended)")
if __name__ == "__main__":
    print(save(edl))
