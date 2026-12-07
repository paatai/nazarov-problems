#!/bin/bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for d in 0.5 0.1 0.01; do
 for b in 0.5 1.0 3.0; do
  timeout 900 python3 run_m3.py --case abs --m 1 --b $b --delta $d --L 300 --R 300 --iters 25 --mono 1 2>&1 | grep -v Warn
 done
done
