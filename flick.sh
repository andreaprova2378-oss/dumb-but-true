#!/bin/bash
# usage: flick.sh file.mp4  -> prints single-frame brightness spikes (flicker) indices
ffmpeg -v error -i "$1" -vf "scale=54:96,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=/tmp/yf.txt" -f null -
grep -o "YAVG=[0-9.]*" /tmp/yf.txt | cut -d= -f2 | python3 -c "
import sys; v=[float(x) for x in sys.stdin]
print('$1', len(v), [i for i in range(1,len(v)-1) if abs(v[i]-v[i-1])>12 and abs(v[i]-v[i+1])>12])"
