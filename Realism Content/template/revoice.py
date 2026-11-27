"""Realism Content - voice swap + sync + mix (run in the Higgsfield sandbox, needs ffmpeg + numpy).

Replaces the generated voices of a /short-drama edit with new ElevenLabs lines, each phrase lined up with the
mouth on screen, then mixes: room sound (old voices cut out) + rain fill + new voices + score -> final mp4.

usage:  python3 revoice.py config.json

config.json (episode 1 example: ../episodes/realism-001-deadline/revoice.config.json):
{
  "duration": 39.58,
  "picture":  "<edit>/drama-work/out/edit/edit_music.mp4",   # video with cards + subtitles
  "room":     "<edit>/drama-work/out/edit/edit_edit.mp4",    # clean edit: the clips' own sound
  "score":    "<edit>/drama-work/music/edit/m1.mp3",
  "out":      "final.mp4",
  "windows":  {"heidi": [[7.49, 11.75], ...], "dante": [[11.64, 12.82], ...]},   # every line, both speakers
  "rain_fill": {"from": 0.0, "to": 4.5, "until": 30.6, "gain": 0.5},            # optional: loop of a silent wet shot
  "tracks": [ {"file": "dante_chavz_full.mp3", "who": "dante"} ],               # optional: full-length voice-changer
                                                                                 #   tracks, gated to that speaker's windows
  "lines": [                                                                     # new TTS lines, placed by phrase
    {"file": "l1.mp3", "pieces": [
        {"src": [0.00, 0.66], "at": 7.565},
        {"src": [1.00, 2.52], "at": 8.685, "tempo": 1.5},
        {"src": [2.54, 4.12], "at": 9.64,  "tempo": 1.12}]},
    {"file": "ano.mp3", "trim": true, "at": 24.228}
  ],
  "levels": {"voices": -15, "score": -26, "final": -14}
}
"""
import json, subprocess, sys
import numpy as np

SR = 44100
TRIM = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse")


def decode(path, af=None):
    cmd = ["ffmpeg", "-loglevel", "error", "-i", path]
    if af:
        cmd += ["-af", af]
    raw = subprocess.run(cmd + ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def fade(x, ms=12):
    n = min(int(ms / 1000 * SR), len(x) // 2)
    if n:
        x[:n] *= np.linspace(0, 1, n)
        x[-n:] *= np.linspace(1, 0, n)
    return x


def gate_expr(wins, pre=0.0, post=0.0):
    return "+".join(f"between(t,{a - pre:.3f},{b + post:.3f})" for a, b in wins) or "0"


def write_wav(x, path):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", path],
                   input=x.astype(np.float32).tobytes(), check=True)


def main(cfg_path):
    c = json.load(open(cfg_path))
    dur, lv = c["duration"], {"voices": -15, "score": -26, "final": -14, **c.get("levels", {})}
    allw = [w for ws in c["windows"].values() for w in ws]

    # 1. room sound with every line window silenced (old voices out)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", c["room"], "-vn", "-ac", "2", "-ar", str(SR),
                    "-af", f"volume='if({gate_expr(allw)},0,1)':eval=frame", "rv_room.wav"], check=True)

    # 2. rain fill under the silenced windows (night scenes only)
    rf = c.get("rain_fill")
    if rf:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", c["room"], "-vn", "-ss", str(rf["from"]),
                        "-to", str(rf["to"]), "-ac", "2", "-ar", str(SR), "rv_rain_src.wav"], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "40", "-i", "rv_rain_src.wav",
                        "-t", str(dur), "-af",
                        f"volume='if(({gate_expr(allw)})*lt(t,{rf['until']}),{rf.get('gain', 0.5)},0)':eval=frame",
                        "rv_rain.wav"], check=True)
    else:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-t", str(dur), "-i",
                        f"anullsrc=r={SR}:cl=stereo", "rv_rain.wav"], check=True)

    # 3. voices: full tracks gated to their speaker + new lines placed phrase by phrase
    v = np.zeros(int((dur + 1) * SR), np.float32)

    def put(x, t):
        i = int(t * SR)
        x = x[: max(0, len(v) - i)]
        v[i:i + len(x)] += x
        return round(t + len(x) / SR, 2)

    for tr in c.get("tracks", []):
        x = decode(tr["file"], f"volume='if({gate_expr(c['windows'][tr['who']], 0.05, 0.1)},1,0)':eval=frame")
        put(x, 0.0)
    for ln in c.get("lines", []):
        if "pieces" in ln:
            for p in ln["pieces"]:
                af = f"atrim={p['src'][0]}:{p['src'][1]},asetpts=N/SR/TB"
                if p.get("tempo", 1) != 1:
                    af += f",atempo={p['tempo']}"
                print(ln["file"], p, "-> ends", put(fade(decode(ln["file"], af)), p["at"]))
        else:
            af = TRIM if ln.get("trim", True) else None
            if ln.get("tempo", 1) != 1:
                af = (af + "," if af else "") + f"atempo={ln['tempo']}"
            print(ln["file"], "at", ln["at"], "-> ends", put(fade(decode(ln["file"], af)), ln["at"]))
    write_wav(v[: int(dur * SR)], "rv_voices_raw.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "rv_voices_raw.wav", "-af",
                    f"highpass=f=80,dynaudnorm=f=150:g=7,loudnorm=I={lv['voices']}:TP=-2", "-ar", str(SR),
                    "rv_voices.wav"], check=True)

    # 4. mix + mux
    fc = (f"[3]atrim=0:{dur},afade=t=out:st={dur - 1.5}:d=1.5,loudnorm=I={lv['score']}:TP=-6,aresample={SR},"
          "pan=stereo|c0=c0|c1=c0[mu];[0]pan=stereo|c0=c0|c1=c0[v];[1]aresample=44100[b];[2]aresample=44100[r];"
          f"[v][b][r][mu]amix=inputs=4:normalize=0,loudnorm=I={lv['final']}:TP=-1.5,atrim=0:{dur}[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "rv_voices.wav", "-i", "rv_room.wav", "-i",
                    "rv_rain.wav", "-i", c["score"], "-filter_complex", fc, "-map", "[a]", "-ar", "48000",
                    "rv_mix.wav"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", c["picture"], "-i", "rv_mix.wav", "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", c["out"]], check=True)
    print("->", c["out"])


if __name__ == "__main__":
    main(sys.argv[1])
