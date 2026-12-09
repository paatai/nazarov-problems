#!/bin/bash
# sweep of the Lemma V probe; results appended to lemmaV_results.txt (2 cores max, nice)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$(dirname "$0")"
for s in 0 1; do
  ( for L in 3 5 7 9 11 13 15; do
      nice -n 10 python3 lemmaV_search.py $L $s 6 2>&1 | grep -E "RESULT|built"
    done ) > lemmaV_results_s$s.txt &
done
wait
