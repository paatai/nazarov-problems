#!/bin/bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for args in "indep_cm.py" "twisted_scan.py T3 8" "twisted_scan.py Sq4 7"; do
  t0=$(date +%s.%N); nice -n 10 timeout 600 python3 $args; rc=$?; t1=$(date +%s.%N)
  echo "$args rc=$rc $(echo "$t1 - $t0" | bc) s"
done
echo DONE
