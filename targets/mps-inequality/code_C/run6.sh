#!/bin/bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /workspace/targets/mps-inequality/code_C
while pgrep -f "run5.sh" > /dev/null; do sleep 10; done
nice -n 10 python3 dyadfix_C.py > log_dyadfix.txt 2>&1
