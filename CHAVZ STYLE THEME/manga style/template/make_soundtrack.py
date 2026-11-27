"""Motion manga soundtrack: voice lines placed at each shot's bubble time + rain + keyboard taps.
Usage (inside the video folder):  python make_soundtrack.py soundtrack.json
soundtrack.json example (times in seconds):
{
  "shots":   [{"dur":5.1,"at":0.3},{"dur":2.2,"at":0.25},{"dur":2.4,"at":0.4},{"dur":3.9,"at":1.0},{"dur":4.4,"at":0.8}],
  "end": 1.6,
  "lines":   [["mika.mp3",0.0,4.35,0,0.3], ["dante.mp3",0.0,1.05,1,0.25]],   # file, cut start, cut end, shot, offset in shot
  "rain_until_shot": 4,          # rain plays until this shot starts (null = no rain)
  "keys": {"shot":3, "at":0.2, "taps":14}   # keyboard taps (null = none)
}
Find each line's cut points with:  ffmpeg -i voice.mp3 -af silencedetect=noise=-38dB:d=0.35 -f null -
Writes soundtrack.wav and timing.json (for motion.py)."""
import json, subprocess, sys

cfg = json.load(open(sys.argv[1]))
shots = cfg["shots"]
starts, acc = [], 0.0
for s in shots:
    starts.append(acc); acc += s["dur"]
total = acc + cfg.get("end", 1.6)
json.dump(shots, open("timing.json", "w"))

inputs, filt, labels = [], [], []
for i, (f, a, b, sh, off) in enumerate(cfg["lines"]):
    inputs += ["-i", f]
    d = int((starts[sh] + off) * 1000)
    filt.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,adelay={d}|{d},volume=1.6[v{i}]")
    labels.append(f"[v{i}]")
n = len(cfg["lines"])
if cfg.get("rain_until_shot") is not None:
    end = starts[cfg["rain_until_shot"]] if cfg["rain_until_shot"] < len(starts) else total
    inputs += ["-f", "lavfi", "-t", str(total), "-i", "anoisesrc=color=pink:amplitude=0.25:seed=4"]
    filt.append(f"[{n}:a]highpass=f=400,lowpass=f=6000,volume=0.18,afade=t=in:d=0.4,"
                f"afade=t=out:st={max(end - 0.6, 0)}:d=0.8[rain]")
    labels.append("[rain]"); n += 1
if cfg.get("keys"):
    k = cfg["keys"]; k0 = starts[k["shot"]] + k["at"]
    inputs += ["-f", "lavfi", "-t", str(total), "-i", "anoisesrc=color=white:amplitude=0.9:seed=9"]
    expr = "+".join(f"between(t,{k0 + 0.11 * j:.3f},{k0 + 0.11 * j + 0.018:.3f})" for j in range(k.get("taps", 14)))
    filt.append(f"[{n}:a]volume='if({expr},0.5,0)':eval=frame,highpass=f=1500[keys]")
    labels.append("[keys]"); n += 1
filt.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0,alimiter=limit=0.95[out]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + inputs +
               ["-filter_complex", ";".join(filt), "-map", "[out]", "-t", str(total), "-ar", "48000",
                "soundtrack.wav"], check=True)
print("soundtrack.wav", round(total, 2), "s  +  timing.json")
