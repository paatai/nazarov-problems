#!/bin/bash
cd /workspace/targets/energy-chain/code_K
for s in 1 2; do
python3 exp03_cma.py data1 40 0 1.0 50 $s 600 64 > log03_data1_L40_s$s.txt 2>&1
python3 exp03_cma.py data0 40 0 1.0 50 $s 600 64 > log03_data0_L40_s$s.txt 2>&1
python3 exp03_cma.py force 0 80 0.25 50 $s 600 64 1.0 > log03_force_K80_s$s.txt 2>&1
python3 exp03_cma.py both 30 60 0.25 50 $s 600 64 1.0 > log03_both_L30_K60_s$s.txt 2>&1
python3 exp03_cma.py per 16 0 1.0 50 $s 600 64 > log03_per_L16_s$s.txt 2>&1
done
