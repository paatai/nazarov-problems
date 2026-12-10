#!/bin/bash
# Constructor B, (N2) scan.  h = 1/64, Lb = 2R  (n = 256 R); 2 FFT workers, nice 10, per-run timeout.
cd "$(dirname "$0")"
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2
run() { nice -n 10 timeout 900 python3 fft_scale.py "$@" || echo "FAILED/TIMEOUT: $*" >> out_fft_scale.txt; }
echo "=== scan start $(date -u +%H:%M:%S)" >> out_fft_scale.txt
for R in 2 4 8 16; do
  n=$((256 * R)); Lb=$((2 * R))
  for N in 4 16 32; do
    for b in 0.3 -0.6; do run gap $N $b $R $n $Lb; done
  done
  for b in 0.3 -0.3; do run pole 4 $b $R $n $Lb; done
done
echo "=== resolution check (h = 1/128) and box check (Lb = 3R)" >> out_fft_scale.txt
run gap 32 0.3 4 2048 8
run gap 32 -0.6 4 2048 8
run gap 32 0.3 4 1536 12
run gap 32 -0.6 4 1536 12
run pole 4 0.3 4 2048 8
echo "=== scan end $(date -u +%H:%M:%S)" >> out_fft_scale.txt
