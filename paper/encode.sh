#!/bin/bash
# Pieces in order -> finished film under 95 MB: encode.sh out.mp4 mix.wav "<filter, e.g. eq=gamma=1.2:saturation=0.82 or null>" 0.mp4 250.mp4 ...
O=$1; M=$2; V=$3; shift 3; L=$(mktemp); for p in "$@"; do echo "file '$(realpath "$p")'" >> "$L"; done
ffmpeg -v error -y -f concat -safe 0 -i "$L" -i "$M" -map 0:v -map 1:a -vf "$V" -c:v libx264 -preset ${PRESET:-medium} -b:v 12M -maxrate 20M -bufsize 24M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 -c:a aac -b:a 256k -movflags +faststart -shortest "$O"
