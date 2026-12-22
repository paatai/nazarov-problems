#!/bin/bash
export OPENBLAS_NUM_THREADS=1
for s in 4 5 6 8 10 12 16; do timeout 3000 nice -n 10 python3 lp_cut.py $s inf C; done > cut_inf.log 2>&1
