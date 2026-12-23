#!/bin/bash
# rebuild every object (about 25 min, two at a time). usage: ./all.sh [names...]
cd "$(dirname "$0")"; L=${@:-store kitchen auction warehouse shed quay clubhouse glove_heap truck oak tickets ball_ugly ball_new crate printer glove_left glove_right hammer}
for n in $L; do case $n in store|kitchen|auction|warehouse|shed|quay|clubhouse|glove_heap|square|hut) s=2048;; truck|oak|tickets|ball_*|chute_*|balloon_*) s=1024;; *) s=512;; esac; echo $n $s; done | xargs -P 2 -L 1 bash -c 'timeout 900 python3 things.py $0 $1 2>&1 | grep -E "^baked|Error"'
