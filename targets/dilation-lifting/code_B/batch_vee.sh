#!/bin/bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for cfg in "0.3 1.0 0.5" "3.0 1.0 0.5" "0.3 1.0 0.1" "3.0 0.3 0.1"; do
 set -- $cfg
 timeout 900 python3 certify.py --case vee --m 1 --eps $1 --b $2 --delta $3 --L 1000 --R 1000 --mono 1 --rounds 6 2>&1 | grep -v Warn | grep -E "case=|round|FINAL"
done
