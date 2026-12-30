#!/bin/bash
# Curated by Paata Ivanisvili
# ./refresh.sh n [n ...] : the running parts of these dimensions restart with the present version of cover.py after their current box
cd "$(dirname "$0")"; cd ../data
for n in "$@"; do for d in part_n${n}_*; do
  p=""; for q in $(pgrep -f "cover.py $n 1500"); do if grep -qz "DATA16=.*/$d\$" /proc/$q/environ 2>/dev/null && [ "$(cat /proc/$q/comm)" = "python3" ]; then p=$q; fi; done
  if [ -n "$p" ]; then touch $d/STOP; ( while kill -0 $p 2>/dev/null; do sleep 1; done; rm -f $d/STOP; echo "$(date +%H:%M:%S) $d" >> ../jobs/refresh.out ) & fi
done; done; wait
