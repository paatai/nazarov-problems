#!/bin/bash
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /workspace/targets/sphere-skeletons/code_A
python3 run.py 6 10000 4 out/u6.json > out/log_u6.txt 2>&1
python3 run.py 7 6000 5 out/u7.json > out/log_u7.txt 2>&1
python3 run.py 5 10000 13 out/c5.json cluster > out/log_c5.txt 2>&1
python3 run.py 8 3000 6 out/u8.json > out/log_u8.txt 2>&1
