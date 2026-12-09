#!/bin/bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /workspace/targets/mps-inequality/code_C
for ex in bgap1.25 bgap1.10 bgap1.50 kadec sturm inter; do nice -n 10 python3 fam_C.py $ex 2 > log_$ex.txt 2>&1; done
