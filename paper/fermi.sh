#!/bin/bash
# One contact sheet from many stills: fermi.sh <film> 0,30,95 out.jpg [columns 9] [width 270]
cd "$(dirname "$0")"; D=$(mktemp -d); node film.mjs $1 stills $2 $D 2>&1 | grep -v " ms$" | cut -c1-300
montage -label '%t' $D/*.jpg -tile ${4:-9}x -geometry ${5:-270}x+2+2 $3; rm -r $D
