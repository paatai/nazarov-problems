#!/bin/bash
# Curated by Paata Ivanisvili
export OMP_NUM_THREADS=1
for n in "$@"; do
  C=/tmp/w65/rel/certs/n${n}_interior.json; P=-
  if [ $n -lt 76 ]; then P=planes$n.json; python3 export_planes.py $n $C $P > /dev/null; fi
  python3 verify2.py $n $C $P all 8 > v2_$n.txt 2>&1; tail -1 v2_$n.txt
done
echo RUNALL-DONE
