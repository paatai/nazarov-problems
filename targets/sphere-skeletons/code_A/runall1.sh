#!/bin/bash
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /workspace/targets/sphere-skeletons/code_A
python3 run.py 3 20000 1 out/u3.json > out/log_u3.txt 2>&1
python3 run.py 4 20000 2 out/u4.json > out/log_u4.txt 2>&1
python3 run.py 5 15000 3 out/u5.json > out/log_u5.txt 2>&1
python3 run.py 3 10000 11 out/c3.json cluster > out/log_c3.txt 2>&1
python3 run.py 4 10000 12 out/c4.json cluster > out/log_c4.txt 2>&1
