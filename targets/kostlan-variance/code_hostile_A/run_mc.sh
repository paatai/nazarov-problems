#!/bin/bash
# Hostile audit A: Monte Carlo driver (two single-threaded processes at most). Output: mc_cubesphere_output.txt
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
( for args in "16 4000 0.1 116" "32 4000 0.1 132" "64 3000 0.1 164"; do nice -n 10 python3 mc_cubesphere.py $args; done ) > /tmp/hostileA/mc_A.txt 2>&1 &
( for args in "32 2000 0.07 232" "32 2000 0.14 332" "128 1500 0.1 228"; do nice -n 10 python3 mc_cubesphere.py $args; done ) > /tmp/hostileA/mc_B.txt 2>&1 &
wait
cat /tmp/hostileA/mc_A.txt /tmp/hostileA/mc_B.txt > mc_cubesphere_output.txt
echo "mc done"
