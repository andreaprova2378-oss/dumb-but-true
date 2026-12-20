#!/bin/bash
# usage: stills_pig.sh frame... -> out/pig/st/f<frame>.jpg (half size)
cd /home/claude/shorts
for f in "$@"; do npx remotion still build_rats RatsShort out/rats/st/f$f.jpg --frame=$f --scale=0.5 --gl=swangle --browser-executable=/usr/bin/google-chrome --log=error --image-format=jpeg 2>&1 | tail -3; done
