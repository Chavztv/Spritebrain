#!/bin/sh
# chavzloop 003 — rebuild the film: sh build.sh  (preview = 540x960 small file; sh build.sh hq = full HQ master)
LIB=/c/Users/owner/lemo-opuscar; export LIB; set -e
HERE=$(cd "$(dirname "$0")" && pwd); OUT="$HERE/.."; NAME=chavzloop-003
cd "$LIB"
node core/render/still.mjs "$HERE" 0 --size 1080x1920 --out "$HERE/out/f0" && cp "$HERE/out/f0/t_0.jpg" "$HERE/frame0.jpg"
node core/render/events.mjs "$HERE"
"$LIB/.venv/Scripts/python.exe" "$HERE/mix.py"
if [ "$1" = "hq" ]; then
  node core/render/video.mjs "$HERE" --fps 30 --size 1080x1920 --workers 4 --out "$HERE/out/video.mp4"
  sh core/render/mux.sh "$HERE/out/video.mp4" "$HERE/out/mix.wav" "$OUT/$NAME.mp4" 30 0
  sh "$HERE/tools/fbmaster.sh" "$HERE/out/video.mp4" "$OUT/$NAME.mp4" "$OUT/$NAME-HQ.mp4"
  "$LIB/.venv/Scripts/python.exe" /c/Users/owner/.claude/skills/chavzvideo/scripts/loopcheck.py "$OUT/$NAME-HQ.mp4"
else
  node core/render/video.mjs "$HERE" --fps 30 --size 1080x1920 --workers 4 --out "$HERE/out/video.mp4"
  sh core/render/mux.sh "$HERE/out/video.mp4" "$HERE/out/mix.wav" "$HERE/out/full.mp4" 30 0
  ffmpeg -v error -y -i "$HERE/out/full.mp4" -vf scale=540:960 -c:v libx264 -crf 26 -preset fast -c:a aac -b:a 128k "$OUT/$NAME-preview.mp4"
  "$LIB/.venv/Scripts/python.exe" /c/Users/owner/.claude/skills/chavzvideo/scripts/loopcheck.py "$OUT/$NAME-preview.mp4"
fi
