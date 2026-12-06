#!/bin/bash
# Two sequential job lists (one core each). Usage: run_A.sh 1|2
# Outputs: out_law<law>_n<n>.txt in this directory (a few KB each).
cd "$(dirname "$0")"
gcc -O2 -o /tmp/saw_max saw_max.c || exit 1
job() { timeout "$4" /tmp/saw_max "$1" "$2" "$((1000 + $1))" "$3" > "out_law$3_n$1.txt"; }
if [ "$1" = 1 ]; then
  job 20 200 0 600; job 30 200 0 600; job 40 200 0 900; job 50 100 0 1200; job 60 40 0 1800
  job 20 200 3 600; job 30 200 3 600; job 40 100 3 1200; job 50 40 3 1800
else
  job 20 200 1 600; job 30 100 1 1200; job 20 200 4 600; job 30 100 4 1200
  job 36 20 1 1800; job 36 20 4 1800; job 20 100 2 1200
fi
echo "list $1 done"
