#!/bin/bash
# Curated by Paata Ivanisvili
# ./disp4.sh n0 n1 : starts the dimensions in order, three parts each; dimension n starts when n-2 is merged, from the leaves of the nearest finished dimension (file ../data/STOP_DISP stops the dispatcher)
cd "$(dirname "$0")"
for n in $(seq $1 $2); do
  [ -d ../data/part_n${n}_0 ] && continue
  while [ ! -f ../data/merged_n$((n-2)) ]; do [ -f ../data/STOP_DISP ] && exit 0; sleep 3; done
  [ -f ../data/STOP_DISP ] && exit 0
  python3 parts.py start $n 3 >> ../jobs/disp4.out 2>&1
  for i in 0 1 2; do setsid nohup ./onep.sh $n $i > ../jobs/onep_${n}_$i.out 2>&1 < /dev/null & done
done
