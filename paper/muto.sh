#!/bin/bash
# silent delivery of a finished render: muto.sh <film> [eq] (eq = pieces drawn before the light was baked in by film.mjs: encode again, 3 minutes) -> /home/claude/fin/<film>.mp4 and a contact sheet, one picture every 1.5 s
cd "$(dirname "$0")"; n=$1; D=/tmp/r/$n; mkdir -p /home/claude/fin; P=$(ls $D | grep -E "^[0-9]+\.mp4$" | sort -n | sed "s#^#$D/#")
s=$(for p in $P; do ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $p; done | tr -d , | awk '{a+=$1} END{print a/30}')
ffmpeg -v error -y -f lavfi -i anullsrc=r=48000:cl=stereo -t $s /tmp/$n.wav; if [ "$2" = eq ]; then PRESET=veryfast ./encode.sh /home/claude/fin/$n.mp4 /tmp/$n.wav "eq=gamma=1.12:saturation=0.92" $P; else for p in $P; do echo "file $p"; done > /tmp/$n.lst; ffmpeg -v error -y -f concat -safe 0 -i /tmp/$n.lst -i /tmp/$n.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 128k -movflags +faststart -shortest /home/claude/fin/$n.mp4; fi
[ $(stat -c %s /home/claude/fin/$n.mp4) -gt 95000000 ] && PRESET=veryfast ./encode.sh /home/claude/fin/$n.mp4 /tmp/$n.wav null $P  # GitHub refuses 100 MB
ffmpeg -v error -y -i /home/claude/fin/$n.mp4 -vf "fps=1/1.5,scale=190:-1,tile=12x4" -frames:v 1 -q:v 4 /home/claude/fin/$n.jpg; ls -la /home/claude/fin/$n.mp4 | awk '{print $5/1e6 " MB"}'; echo "$s s"
