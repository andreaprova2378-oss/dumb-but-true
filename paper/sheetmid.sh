#!/bin/bash
# one still in the first tenth, one at 60% of every shot: sheetmid.sh <film> <out prefix> [columns] [width] [per sheet]
cd "$(dirname "$0")"; F=$(node film.mjs $1 info | python3 -c "
import json,sys; d=json.load(sys.stdin); a=[*d['acts'],d['total']/30]; o=[]
for x,y in zip(a,a[1:]): o+=[int((x+(y-x)*.15)*30)+1, int((x+(y-x)*.68)*30)]
print(' '.join(map(str,o)))"); D=$(mktemp -d); node film.mjs $1 stills $(echo $F | tr ' ' ',') $D 2>&1 | grep -v " ms$" | cut -c1-300
montage -label '%t' $D/*.jpg -tile ${3:-8}x4 -geometry ${4:-240}x+2+2 $2-%d.jpg; rm -r $D
