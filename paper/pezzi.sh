#!/bin/bash
# Render only some shots, two at a time, from a frozen copy of the code: pezzi.sh <film> <out dir> 135-260 809-924 ...  -> <out dir>/135.mp4 (then join.py)
cd "$(dirname "$0")"; F=$1; D=$2; shift 2; mkdir -p "$D/code"; cp -r *.js *.mjs videos city "$D/code/"; ln -sfn "$PWD/node_modules" "$D/code/node_modules"
[ -d "../$F" ] && ln -sfn "$(cd ..; pwd)/$F" "$D/$F"; cd "$D/code"
printf '%s\n' "$@" | xargs -P $(pgrep -f scape.py >/dev/null && echo 1 || echo 2) -I{} bash -c 'r={}; a=${r%-*}; node film.mjs '"$F"' part $a ${r#*-} ../$a.mp4 && echo "$(date +%H:%M:%S) $r ok" >> ../log.txt || echo "$r FAILED" >> ../log.txt'
echo done >> ../log.txt
