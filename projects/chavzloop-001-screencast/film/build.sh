#!/bin/sh
# chavzloop 001 — rebuild the whole film: sh build.sh
LIB=/c/Users/owner/lemo-opuscar
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
export LIB
[ -f "$LIB/core/render/video.mjs" ] || { echo "set LIB to the library folder"; exit 1; }
sh "$HERE/tools/fonts.sh"
cd "$LIB"
NAME=chavzloop-001
OUT="$HERE/.."
# 1. the film's own first frame — the render preview shows it, and the last frame pushes into it (the loop)
node core/render/still.mjs "$HERE" 0 --size 1080x1920 --out "$HERE/out/f0" && cp "$HERE/out/f0/t_0.jpg" "$HERE/frame0.jpg"
# 2. events → score + foley + voice
node core/render/events.mjs "$HERE"
"$LIB/.venv/bin/python" "$HERE/mix.py"
# 3. picture, 30 fps, 1080×1920
node core/render/video.mjs "$HERE" --fps 30 --size 1080x1920 --workers 4 --out "$HERE/out/video.mp4"
# 4. mux, −14 LUFS, no grain (Teng approved the ungraded v1 look)
sh core/render/mux.sh "$HERE/out/video.mp4" "$HERE/out/mix.wav" "$OUT/$NAME.mp4" 30 0
# 5. poster + subtitles
node core/render/still.mjs "$HERE" 24.2 --size 1080x1920 --q nosubs=1 --out "$HERE/out/po" && cp "$HERE/out/po/t_24.2.jpg" "$OUT/poster.jpg"
node "$HERE/tools/subs.mjs" && "$LIB/.venv/bin/python" core/render/srt.py "$HERE/out/subs.json" "$OUT/$NAME.srt"
# 6. loop gate
"$LIB/.venv/Scripts/python.exe" /c/Users/owner/.claude/skills/chavzvideo/scripts/loopcheck.py "$OUT/$NAME.mp4"
# 7. high-quality Facebook master (this is the file to post)
sh "$HERE/tools/fbmaster.sh" "$HERE/out/video.mp4" "$OUT/$NAME.mp4" "$OUT/$NAME-HQ.mp4"
"$LIB/.venv/Scripts/python.exe" /c/Users/owner/.claude/skills/chavzvideo/scripts/loopcheck.py "$OUT/$NAME-HQ.mp4"
echo "built $OUT/$NAME.mp4 and $OUT/$NAME-HQ.mp4"
