"""Place earshot bank sounds on the draft's visual cues. Writes assets/earshot/sfx-stem.wav and cues.json."""
import json, numpy as np, soundfile as sf
from earshot.forge import kit
B = 'assets/earshot/'
lock = json.load(open(B + 'kit/kit.lock.json'))
bed = B + 'voice-bed.wav'
SR, D = 48000, 33.4
CUES = [  # role, take index, cue seconds, what the picture does
    ('land.light', 0, 23.54, 'source tap ripple on Daddy'),
    ('tock', 0, 24.00, 'game pauses, Calling Daddy'),
    ('bell', 0, 26.60, 'home screen payoff'),
    ('land', 0, 29.88, 'Harbor Kids logo lands'),
]
stem, out = np.zeros((int(D * SR), 2)), []
for name, i, cue, why in CUES:
    role = lock['roles'][name]; take = role['takes'][i]
    y, sr = sf.read(B + 'kit/' + take['file'], always_2d=True)
    assert sr == SR
    if y.shape[1] == 1: y = np.repeat(y, 2, 1)
    level = kit.bed_level(bed, cue); g = kit.gain_db(take, role, level); t = kit.place(take, role, cue)
    a = int(t * SR); stem[a:a + len(y)] += y * 10 ** (g / 20)
    out.append(dict(role=name, sound=role.get('sound'), file=take['file'], cue=cue, start=t, bed_lufs=level, gain_db=g, why=why))
    print(out[-1])
sf.write(B + 'sfx-stem.wav', stem, SR, subtype='FLOAT')
json.dump(out, open(B + 'cues.json', 'w'), indent=1)
