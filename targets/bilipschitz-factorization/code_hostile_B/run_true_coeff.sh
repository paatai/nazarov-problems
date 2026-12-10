#!/bin/bash
# Hostile audit B: Theorem 1 mechanism with the true NPS coefficient (phi = 2 J0(|z|), lambda = 1). 2 threads, nice 10.
cd "$(dirname "$0")"
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2
rm -f out_scale_true_coeff.txt
run() { nice -n 10 timeout 900 python3 scale_true_coeff.py "$@" > /dev/null 2>> log_true_coeff.txt || echo "FAILED/TIMEOUT: $*" >> out_scale_true_coeff.txt; }
echo "=== h = 1/64, R = 8 (alpha = 0: b = -beta; alpha = pi/2: b = +beta)" >> out_scale_true_coeff.txt
for d in 0.02 0.005; do for N in 4 16 32; do for a in 0 1.5707963; do run $N $a $d 8 2048; done; done; done
echo "=== h = 1/256, R = 4" >> out_scale_true_coeff.txt
for N in 32 64; do for a in 0 1.5707963; do run $N $a 0.005 4 4096; done; done
echo "=== h = 1/64, R = 16, delta = 0.002 (outer r = 0.04)" >> out_scale_true_coeff.txt
for N in 16 32; do run $N 0 0.002 16 4096; done
echo "=== done $(date -u +%H:%M:%S)" >> out_scale_true_coeff.txt
