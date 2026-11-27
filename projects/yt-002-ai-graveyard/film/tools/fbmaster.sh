#!/bin/sh
# High-quality Facebook master. Usage: sh tools/fbmaster.sh <picture.mp4> <final-with-audio.mp4> <out.mp4>
#   picture  = film/out/video.mp4 (the CRF-14 render, before the mux squeezes it)
#   final    = the delivered NNN.mp4 (its audio is already mixed and at -14 LUFS; copied untouched)
# Why: the normal mux gives ~2 Mbps, full-range, untagged video. Facebook recompresses every upload, so a thin,
# oddly-tagged file comes out soft ("480p look"). This writes what Facebook wants: H.264 High, 1080x1920, 30 fps CFR,
# ~12 Mbps, standard (TV) range, BT.709 tagged, 2-second keyframes, AAC, faststart.
set -e
PIC="$1"; FIN="$2"; OUT="$3"
LOG="$(dirname "$OUT")/fbpass"
VF="scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p"
COMMON="-c:v libx264 -preset slow -profile:v high -level 4.2 -b:v 12M -maxrate 16M -bufsize 24M -r 30 -g 60 -bf 2 -tune animation -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv $FBEXTRA"
ffmpeg -v error -y -i "$PIC" -vf "$VF" $COMMON -pass 1 -passlogfile "$LOG" -an -f null NUL
ffmpeg -v error -y -i "$PIC" -i "$FIN" -map 0:v:0 -map 1:a:0 -vf "$VF" $COMMON -pass 2 -passlogfile "$LOG" \
  -c:a copy -movflags +faststart "$OUT"
rm -f "$LOG"*
echo "wrote $OUT"
