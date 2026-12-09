#!/bin/bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /workspace/targets/mps-inequality/code_C
while pgrep -f "run1.sh" > /dev/null; do sleep 10; done
nice -n 10 python3 mellin_C.py > log_mellin.txt 2>&1
nice -n 10 python3 dense_C.py dense > log_dense.txt 2>&1
