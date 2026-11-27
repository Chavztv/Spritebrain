"""
chavzloop: full transcript of a downloaded video, with word timings.

    <CHAVZ_PHASE1B venv python> -I transcribe.py <video_or_audio> <out_dir> [--model medium]

Writes <out_dir>/transcript.txt (the complete text, one segment per line with
timestamps) and <out_dir>/words.json (every word with start/end seconds).
Uses the faster-whisper models already downloaded for CHAVZ_PHASE1B (offline).
"""
import argparse
import json
import os
import time

os.environ.setdefault("HF_HUB_OFFLINE", "1")
from faster_whisper import WhisperModel  # noqa: E402

CACHE = r"F:\dante\CLAUDE\CHAVZ_PHASE1B\cache\faster_whisper"

ap = argparse.ArgumentParser()
ap.add_argument("media")
ap.add_argument("out_dir")
ap.add_argument("--model", default="medium")
args = ap.parse_args()
os.makedirs(args.out_dir, exist_ok=True)

t0 = time.time()
model = WhisperModel(args.model, device="cpu", compute_type="int8", download_root=CACHE, cpu_threads=os.cpu_count() or 4)
segments, info = model.transcribe(args.media, beam_size=5, word_timestamps=True, vad_filter=True, condition_on_previous_text=True)

lines, words = [], []
for s in segments:
    lines.append(f"[{s.start:6.2f} - {s.end:6.2f}] {s.text.strip()}")
    for w in s.words or []:
        words.append({"start": round(w.start, 2), "end": round(w.end, 2), "word": w.word.strip()})

with open(os.path.join(args.out_dir, "transcript.txt"), "w", encoding="utf-8") as f:
    f.write(f"# language: {info.language} ({info.language_probability:.2f})  model: {args.model}\n")
    f.write("\n".join(lines) + "\n")
with open(os.path.join(args.out_dir, "words.json"), "w", encoding="utf-8") as f:
    json.dump(words, f, ensure_ascii=False, indent=1)
print(f"done in {time.time() - t0:.0f}s: {len(lines)} segments, {len(words)} words, language {info.language}")
