#!/bin/bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
t0=$(date +%s.%N); nice -n 10 timeout 600 python3 twisted_scan.py H7 5; rc=$?; t1=$(date +%s.%N)
echo "H7 5 rc=$rc $(echo "$t1 - $t0" | bc) s"
echo DONE
