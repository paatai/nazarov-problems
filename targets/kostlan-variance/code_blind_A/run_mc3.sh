#!/bin/bash
# S^3 Monte Carlo batch (evidence only); one core per job.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$(dirname "$0")"
if [ "$1" = "a" ]; then
  for args in "16 4000 10 501" "36 3000 10 502" "64 2000 10 503" "64 1000 14 504" "64 500 20 505" "100 1500 10 506"; do
    nice -n 10 python3 mc_kostlan_s3.py $args
  done >> mc_s3_run_a.log 2>&1
else
  for args in "196 800 10 601" "400 200 10 602"; do
    nice -n 10 python3 mc_kostlan_s3.py $args
  done >> mc_s3_run_b.log 2>&1
fi
