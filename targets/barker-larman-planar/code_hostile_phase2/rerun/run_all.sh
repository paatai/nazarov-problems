#!/bin/bash
# Rerun of the constructor's certificate (code_A/rigorous_defect.py, unmodified) on copies of the
# M=256 coefficient files, so that the logs land in this folder.  Two jobs at a time.
cd "$(dirname "$0")"
S=../../code_A/rigorous_defect.py
run() { timeout 900 nice -n 10 python3 $S hp_gn_coeffs_d$1_M256.txt $2 $3 $4 512 > stdout_d$1.txt 2>&1; echo "d=$1 exit=$?" >> status.txt; }
rm -f status.txt
run 0.08 600 0.2 0.25 &
run 0.12 600 0.18 0.25 &
wait
run 0.2 700 0.15 0.25 &
run 0.25 700 0.12 0.25 &
wait
run 0.3 1800 0.04 0.15 &
run 0.35 3000 0.02 0.15 &
wait
echo ALLDONE >> status.txt
