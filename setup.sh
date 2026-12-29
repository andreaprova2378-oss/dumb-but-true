#!/bin/bash
# Everything a new session needs to make a film (about 5 min). Safe to run again.
set -e; cd "$(dirname "$0")"; R=$PWD
pip install -q --break-system-packages bpy soundfile sherpa-onnx scipy numpy
(cd paper && npm i --silent)
T=/home/claude/tts; M=sherpa-onnx-zipformer-small-en-2023-06-26; mkdir -p $T
[ -d $T/$M ] || curl -sSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$M.tar.bz2 | tar xj -C $T
cd "$R/paper/city"; for f in cars props garage rooms places eagle city street animals port roof kitp airport movewall lastcar letter ladder rope deer santa giftex gift monst whistle sawbridge plug nine test20 glue toll snowcar dragon balloon; do python3 $f.py > /tmp/city_$f.log 2>&1 || { echo "FAILED $f: /tmp/city_$f.log"; exit 1; }; done
cd "$R/paper"; node film.mjs harbour stills 30 /tmp/setup_test && ls /tmp/setup_test/* && echo "READY: look at that image, it must show the magician and the lit harbour"
