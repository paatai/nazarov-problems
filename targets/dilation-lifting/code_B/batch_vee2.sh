#!/bin/bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for cfg in "10 0.3 0.1" "30 0.3 0.1" "100 0.3 0.1" "10 1.0 0.5" "30 1.0 0.5" "100 1.0 0.5" "1000 1.0 0.5" "30 3.0 0.02"; do
 set -- $cfg
 echo "eps=$1 b=$2 delta=$3"
 timeout 600 python3 certify.py --case vee --m 1 --eps $1 --b $2 --delta $3 --L 1000 --R 1000 --mono 1 --rounds 3 2>&1 | grep -v Warn | grep -E "case=|FINAL"
done
