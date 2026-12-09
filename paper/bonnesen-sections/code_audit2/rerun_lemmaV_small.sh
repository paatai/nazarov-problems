#!/bin/bash
cd /tmp/audit2/code
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
( for L in 3 5 7 9; do python3 lemmaV_search.py $L 2 6 2>&1 | grep -E "RESULT|built"; done ) > lemmaV_rerun_s2.txt &
( for L in 3 5 7; do python3 lemmaV_search.py $L 0 6 2>&1 | grep -E "RESULT|built"; done ) > lemmaV_rerun_s0.txt &
( for L in 3 5 7; do python3 lemmaV_search.py $L 1 6 2>&1 | grep -E "RESULT|built"; done ) > lemmaV_rerun_s1.txt &
wait
echo LVDONE > /tmp/audit2/lemmaV_done.txt
