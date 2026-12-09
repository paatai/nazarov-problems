#!/bin/bash
cd /tmp/audit1v2_code
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
run() { name=$1; shift; s=$(date +%s); nice -n 10 timeout 600 "$@" > rerun/$name.txt 2> rerun/$name.err; echo "$name exit=$? secs=$(( $(date +%s)-s ))" >> rerun/lane3.log; }
run vw_adv_default python3 vw_adversarial.py
run worst_case python3 worst_case.py
echo DONE >> rerun/lane3.log
