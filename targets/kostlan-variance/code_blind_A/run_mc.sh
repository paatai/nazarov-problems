#!/bin/bash
# Monte Carlo runs for mc_kostlan_s2.py (two background jobs, one core each).
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$(dirname "$0")"
if [ "$1" = "a" ]; then
  for args in "16 4000 30 101" "36 4000 30 102" "64 3000 30 103" "100 3000 30 104" "100 1500 50 105"; do
    nice -n 10 python3 mc_kostlan_s2.py $args 16
  done >> mc_run_a.log 2>&1
else
  for args in "196 2000 30 201" "400 1200 30 202" "800 600 30 203" "1600 300 30 204"; do
    nice -n 10 python3 mc_kostlan_s2.py $args 4
  done >> mc_run_b.log 2>&1
fi
