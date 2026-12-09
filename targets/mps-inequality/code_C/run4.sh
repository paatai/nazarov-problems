#!/bin/bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /workspace/targets/mps-inequality/code_C
while pgrep -f "run2.sh" > /dev/null; do sleep 10; done
nice -n 10 python3 dense_C.py free > log_free.txt 2>&1
