#!/bin/bash
# contact sheet: sheet.sh <video> <n frames> <out.jpg> [columns] | sheet.sh <video> f:0,30,95 <out.jpg> [columns]
set -e; cd "$(dirname "$0")"; T=$(node film.mjs $1 info | grep -o '"total":[0-9]*' | cut -d: -f2)
case $2 in f:*) L=${2#f:};; *) L=$(python3 -c "print(','.join(str(int((i+.5)*$T/$2)) for i in range($2)))");; esac
D=$(mktemp -d); node film.mjs $1 stills $L $D | tail -1; montage -label '%t' $D/*.jpg -tile ${4:-10}x -geometry 240x427+3+3 $3
