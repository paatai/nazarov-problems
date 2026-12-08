#!/bin/bash
# Negative tests of the Thm 3 certificate on the delta = 0.08 body (two jobs at a time, nice 10, timeout 900).
cd "$(dirname "$0")"
S=../../code_A/rigorous_defect.py
for x in P4 P5 P6 P7; do cp hp_gn_coeffs_d0.08_M256.txt hp_gn_coeffs_$x.txt; done
run() { name=$1; shift; timeout 900 nice -n 10 "$@" > stdout_$name.txt 2>&1; echo "$name exit=$?" >> status.txt; }
rm -f status.txt
run P1 python3 $S hp_gn_coeffs_P1.txt 600 0.2 0.25 512 &
run P2 python3 $S hp_gn_coeffs_P2.txt 600 0.2 0.25 512 &
wait
run P3 python3 $S hp_gn_coeffs_P3.txt 600 0.2 0.25 512 &
run P8 python3 $S hp_gn_coeffs_P8.txt 600 0.2 0.25 512 &
wait
run P4 python3 $S hp_gn_coeffs_P4.txt 600 0.22 0.25 512 &
run P5 python3 $S hp_gn_coeffs_P5.txt 100 0.2 0.25 512 &
wait
ETA=1e-30 run P6 python3 rd_shift.py hp_gn_coeffs_P6.txt 600 0.2 0.25 512 &
run P7 python3 $S hp_gn_coeffs_P7.txt 600 0.2 0.25 128 &
wait
echo ALLDONE >> status.txt
