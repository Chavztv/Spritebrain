#!/bin/sh
# chavzloop 008 — rebuild the whole film: sh build.sh
LIB=/c/Users/owner/lemo-opuscar; export LIB; set -e
HERE=$(cd "$(dirname "$0")" && pwd); OUT="$HERE/.."; NAME=chavzloop-008
cd "$LIB"
node core/render/still.mjs "$HERE" 0 --size 1080x1920 --q nosubs=1 --out "$HERE/out/f0" && cp "$HERE/out/f0/t_0.jpg" "$HERE/frame0.jpg"
node core/render/events.mjs "$HERE"
"$LIB/.venv/Scripts/python.exe" "$HERE/mix.py"
node core/render/video.mjs "$HERE" --fps 30 --size 1080x1920 --workers 4 --out "$HERE/out/video.mp4"
sh core/render/mux.sh "$HERE/out/video.mp4" "$HERE/out/mix.wav" "$OUT/$NAME.mp4" 30 0
"$LIB/.venv/Scripts/python.exe" /c/Users/owner/.claude/skills/chavzvideo/scripts/loopcheck.py "$OUT/$NAME.mp4"
sh "$HERE/tools/fbmaster.sh" "$HERE/out/video.mp4" "$OUT/$NAME.mp4" "$OUT/$NAME-HQ.mp4"
"$LIB/.venv/Scripts/python.exe" /c/Users/owner/.claude/skills/chavzvideo/scripts/loopcheck.py "$OUT/$NAME-HQ.mp4"
echo "built $OUT/$NAME.mp4 and $OUT/$NAME-HQ.mp4"
