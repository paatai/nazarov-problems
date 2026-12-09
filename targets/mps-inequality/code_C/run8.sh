#!/bin/bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /workspace/targets/mps-inequality/code_C
nice -n 10 python3 dyadfix2_C.py > log_dyadfix2.txt 2>&1
