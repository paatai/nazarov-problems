#!/bin/bash
# Hostile audit B: rerun of constructor B's section 6 numerics (copies of code_B scripts, output redirected here).
cd "$(dirname "$0")"
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2
echo "=== N1 rerun start $(date -u +%H:%M:%S)" > out_rerun_log.txt
nice -n 10 timeout 1200 python3 rerun_check_lemmaC.py > /dev/null 2>> out_rerun_log.txt
echo "=== N1 rerun end $(date -u +%H:%M:%S)" >> out_rerun_log.txt
run() { nice -n 10 timeout 900 python3 rerun_fft_scale.py "$@" >> out_rerun_log.txt 2>&1 || echo "FAILED/TIMEOUT: $*" >> out_rerun_fft_scale.txt; }
echo "=== N2 rerun subset start $(date -u +%H:%M:%S)" >> out_rerun_fft_scale.txt
for R in 2 4 8; do
  n=$((256 * R)); Lb=$((2 * R))
  for N in 4 16 32; do
    for b in 0.3 -0.6; do run gap $N $b $R $n $Lb; done
  done
  for b in 0.3 -0.3; do run pole 4 $b $R $n $Lb; done
done
for N in 64 128; do for b in 0.3 -0.6; do run gap $N $b 2 2048 4; done; done
run zero 4 0.3 8 2048 16
run zero 16 -0.6 8 2048 16
echo "=== N2 rerun subset end $(date -u +%H:%M:%S)" >> out_rerun_fft_scale.txt
