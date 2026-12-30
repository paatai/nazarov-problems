#!/bin/bash
# Curated by Paata Ivanisvili
# production of part i of dimension n: ./onep.sh n i ; the part which finishes last merges, repairs and runs the final check (finish.sh)
cd "$(dirname "$0")"
export NOSIDE=1 DATA16=../data/part_n$1_$2
for i in $(seq 1 400); do
  python3 cover.py $1 1500 >> ../data/log_n$1_$2.txt 2>&1
  rc=$?; echo "$(date +%H:%M:%S) rc=$rc" >> ../data/log_n$1_$2.txt
  if [ $rc -eq 0 ]; then break; fi
done
unset DATA16
if mkdir ../data/merge_n$1 2>/dev/null; then ./finish.sh $1 || rmdir ../data/merge_n$1; fi
