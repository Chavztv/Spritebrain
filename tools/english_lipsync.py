"""English lip-sync for Chavz (YouTube, 2026-11-22): Rhubarb Lip Sync listens to the voice -> Chavz mouth cues.

    tools/rhubarb/Rhubarb-Lip-Sync-1.14.0-Windows/rhubarb.exe -r pocketSphinx -d dialog.txt -f json --extendedShapes GHX -o rhubarb.json voice.wav
    python tools/english_lipsync.py rhubarb.json mouth.json [--lead 0.02]
    python tools/english_lipsync.py --test

Taglish videos keep tools/taglish_lipsync.py (letters = sounds). English spelling is not phonetic, so English uses
Rhubarb, which finds the sounds in the audio (the script text is passed with -d to help it).
Rhubarb shapes -> Chavz library mouths, with Teng's rules (no smile 'ee', no tongue 'l', no wide 'ah' scream mouth):
  A closed (M B P) -> mbp   B teeth (K S T, most consonants, EE) -> small   C open (EH AE) -> mid   D wide (AA) -> mid
  E rounded (AO ER) -> oh   F puckered (UW OW W) -> oo   G teeth on lip (F V) -> fv   H tongue (L) -> small   X rest -> rest
Visual lead: lips form just before the sound, so every cue starts LEAD s earlier. Output = {"mouthCues": [{start,end,value}]}.
"""
import json, sys

MAP = {'A': 'mbp', 'B': 'small', 'C': 'mid', 'D': 'mid', 'E': 'oh', 'F': 'oo', 'G': 'fv', 'H': 'small', 'X': 'rest'}

def convert(cues, lead=.02):
    out = []
    for c in cues:
        v = MAP[c['value']]
        s, e = max(0.0, c['start'] - lead), max(0.0, c['end'] - lead)
        if e <= s: continue
        if out and out[-1]['value'] == v and abs(out[-1]['end'] - s) < 1e-6: out[-1]['end'] = round(e, 4)   # merge repeats
        else: out.append({'start': round(s, 4), 'end': round(e, 4), 'value': v})
    return out

def test():
    cues = [{'start': 0, 'end': .2, 'value': 'X'}, {'start': .2, 'end': .3, 'value': 'A'}, {'start': .3, 'end': .5, 'value': 'D'},
            {'start': .5, 'end': .6, 'value': 'C'}, {'start': .6, 'end': .7, 'value': 'H'}, {'start': .7, 'end': .9, 'value': 'X'}]
    o = convert(cues, .04)
    assert [c['value'] for c in o] == ['rest', 'mbp', 'mid', 'small', 'rest'], o      # D + C merge into one mid
    assert o[1]['start'] == .16 and o[0]['start'] == 0, o
    assert not any(c['value'] in ('ee', 'l', 'ah') for c in o)                          # Teng's banned mouths never appear
    print('english_lipsync test ok')

if __name__ == '__main__':
    if '--test' in sys.argv: test(); sys.exit()
    src, dst = sys.argv[1], sys.argv[2]
    lead = float(sys.argv[sys.argv.index('--lead') + 1]) if '--lead' in sys.argv else .02
    cues = convert(json.load(open(src))['mouthCues'], lead)
    json.dump({'mouthCues': cues}, open(dst, 'w'), indent=0)
    from collections import Counter
    print(f'{len(cues)} cues -> {dst} |', dict(Counter(c["value"] for c in cues)))
