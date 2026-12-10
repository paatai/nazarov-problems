#!/bin/bash
# Constructor B, (N2) extension: large N at h = 1/256, a resolution check at N = 32, and R = 32 at h = 1/64.
cd "$(dirname "$0")"
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2
run() { nice -n 10 timeout 1200 python3 fft_scale.py "$@" || echo "FAILED/TIMEOUT: $*" >> out_fft_scale.txt; }
echo "=== extension start $(date -u +%H:%M:%S): h = 1/256" >> out_fft_scale.txt
for N in 32 64 128; do
  for b in 0.3 -0.6; do
    run gap $N $b 2 2048 4
    run gap $N $b 4 4096 8
  done
done
echo "=== R = 32, h = 1/64" >> out_fft_scale.txt
run gap 16 0.3 32 8192 64
run gap 16 -0.6 32 8192 64
run pole 4 0.3 32 8192 64
echo "=== extension end $(date -u +%H:%M:%S)" >> out_fft_scale.txt
