#!/bin/bash
# Second batch of Monte Carlo runs (larger samples, resolution check); one core per job.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$(dirname "$0")"
if [ "$1" = "a" ]; then
  for args in "25 20000 30 301" "50 15000 30 302" "100 10000 30 303" "200 6000 30 304" "400 3000 20 305" "400 3000 50 306"; do
    nice -n 10 python3 mc_kostlan_s2.py $args 16
  done >> mc_run2_a.log 2>&1
else
  for args in "400 5000 30 401" "800 3000 30 402" "1600 1500 30 403"; do
    nice -n 10 python3 mc_kostlan_s2.py $args 4
  done >> mc_run2_b.log 2>&1
fi
