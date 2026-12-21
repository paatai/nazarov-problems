#!/bin/bash
# Grid control: the d=80 runs of run_all.sh repeated with 12 points per correlation length, same seeds (paired samples).
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
OUT=/tmp/avl_audit/mc
cd "$(dirname "$0")"
nice -n 10 python3 torus_mc.py 1 80 3000 1080 12 > $OUT/hi_b1_d80.txt &
nice -n 10 python3 torus_mc.py 2 80 3000 2080 12 > $OUT/hi_b2_d80.txt &
wait
nice -n 10 python3 hires_check.py
