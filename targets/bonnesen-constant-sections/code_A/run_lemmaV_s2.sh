#!/bin/bash
# s=2 sweep of the Lemma V probe (1 core, nice); also L=17,19 for s=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$(dirname "$0")"
( for L in 3 5 7 9 11 13 15 17; do
    nice -n 10 python3 lemmaV_search.py $L 2 6 2>&1 | grep -E "RESULT|built"
  done ) > lemmaV_results_s2.txt &
( for L in 17 19; do
    nice -n 10 python3 lemmaV_search.py $L 1 4 2>&1 | grep -E "RESULT|built"
  done ) > lemmaV_results_s1_large.txt &
wait
