#!/bin/bash
# full render + sound + checks: finish.sh <name>  ->  paper/out/<name>_final.mp4 and <name>_sheet.jpg
set -e; cd "$(dirname "$0")"; n=$1
node film.mjs $n all out/${n}_v.mp4
ffmpeg -v error -y -i out/${n}_v.mp4 -i ../$n/audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest out/${n}_final.mp4
ffmpeg -v error -y -i out/${n}_v.mp4 -vf "fps=1,scale=216:-1,tile=11x6" -frames:v 1 out/${n}_sheet.jpg
ffmpeg -hide_banner -i out/${n}_final.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|Peak:"
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of compact out/${n}_final.mp4
