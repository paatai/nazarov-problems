#!/bin/bash
# Second batch (larger n). Usage: run_A2.sh 1|2
cd "$(dirname "$0")"
job() { timeout "$4" /tmp/saw_max "$1" "$2" "$((1000 + $1))" "$3" > "out_law$3_n$1.txt"; }
if [ "$1" = 1 ]; then
  job 70 40 0 1800; job 80 20 0 1800; job 60 20 3 1800
else
  job 40 20 4 1500; job 40 12 1 1500
fi
echo "list $1 done"
