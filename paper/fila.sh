# One job at a time (Blender and a film together run out of memory). Lines in /tmp/jobs.txt: "pano x", "film x", "part x 150-300 450-600"; done ones in /tmp/jobs.done. nohup setsid bash paper/fila.sh &
cd "$(dirname "$0")"; touch /tmp/jobs.txt /tmp/jobs.done
while [ -f /tmp/jobs.hold ]; do sleep 1; done
while true; do L=$(head -1 /tmp/jobs.txt); [ -z "$L" ] && { sleep 3; continue; }; sed -i 1d /tmp/jobs.txt; set -- $L; echo "$L $(date +%H:%M)" > /tmp/jobs.now; s=$(date +%s)
if [ $1 = pano ]; then (cd city; python3 scape.py $2 > /tmp/sc_$2.log 2>&1) && r=ok || r=FAILED
elif [ $1 = part ]; then n=$2; shift 2; ./pezzi.sh $n /tmp/r/$n "$@" >> /tmp/r/$n.log 2>&1; r="parts $*"; set -- part $n
else n=$2; T=$(node film.mjs $n info 2>/dev/null | python3 -c "import json,sys; print(json.load(sys.stdin)['total'])"); rm -rf /tmp/r/$n; mkdir -p /tmp/r/$n; P=""; for a in $(seq 0 150 $((T-1))); do b=$((a+150)); [ $b -gt $T ] && b=$T; P="$P $a-$b"; done; ./pezzi.sh $n /tmp/r/$n $P > /tmp/r/$n.log 2>&1; r="ok $T frames, failed $(grep -c FAILED /tmp/r/$n/log.txt)"; fi
echo "$1 $2 $r $(( $(date +%s)-s ))s $(date +%H:%M)" >> /tmp/jobs.done; done
