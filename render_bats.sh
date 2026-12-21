#!/bin/bash
# worker: claims 200-frame chunks via mkdir locks; run two of these in parallel (each concurrency 1)
cd /home/claude/shorts
D=out/bats/parts; mkdir -p $D
for a in $(seq 0 200 1719); do
  b=$((a+199)); [ $b -gt 1719 ] && b=1719
  mkdir $D/lock_$a 2>/dev/null || continue
  f=$D/p_$(printf %04d $a).mp4
  npx remotion render build_bats BatsShort $f.tmp.mp4 --frames=$a-$b --gl=swangle --browser-executable=/usr/bin/google-chrome --concurrency=1 --codec=h264 --crf=16 --log=error > $D/log_$a.txt 2>&1 && mv $f.tmp.mp4 $f
  echo "done $a-$b $(date +%T)" >> $D/progress.txt
done
