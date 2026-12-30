#!/bin/bash
# Curated by Paata Ivanisvili
# ./resplit.sh n k : clean stop of all parts of dimension n (every process finishes its current box), the open boxes are distributed over k parts, restart
cd "$(dirname "$0")"
pkill -f "onep.sh $1 "; for d in ../data/part_n$1_*; do touch $d/STOP; done
while pgrep -f "cover.py $1 1500" > /dev/null; do sleep 1; done
python3 moreparts.py $1 $2 >> ../jobs/resplit.out 2>&1; rm -f ../data/part_n$1_*/STOP; rmdir ../data/merge_n$1 2>/dev/null
for i in $(seq 0 $(($2-1))); do setsid nohup ./onep.sh $1 $i > ../jobs/onep_$1_$i.out 2>&1 < /dev/null & done
echo "$(date +%H:%M:%S) resplit $1 $2" >> ../jobs/resplit.out
