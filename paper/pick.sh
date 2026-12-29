#!/bin/bash
# full-size stills to look for bugs, three side by side: pick.sh <film> f1,f2,f3,... out.jpg [columns] [width]
cd "$(dirname "$0")"; ./fermi.sh $1 $2 $3 ${4:-4} ${5:-480}
