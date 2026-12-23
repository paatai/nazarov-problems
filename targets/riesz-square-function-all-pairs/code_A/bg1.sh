#!/bin/bash
export OPENBLAS_NUM_THREADS=1
for a in "9 18" "10 20" "11 22" "12 24" "13 26" "14 28" "16 32" "20 40"; do timeout 3000 nice -n 10 python3 lp_cut.py $a P; done > cut_finite.log 2>&1
