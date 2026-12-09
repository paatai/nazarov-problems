#!/bin/bash
# Independent re-certification of the delta = 0.08 bodies (M = 256 and M = 128) by real-variable Taylor models with
# Lagrange remainders on 1609 subintervals of [0, pi/4] (h = 2^-12, order 30, 400 bits), plus the global checks.
# Written blind to rigorous_defect.py (see the paper, Section 6.4).  Two lanes, nice 10, each step under `timeout 900`.
# Optional argument "iv" also runs the mpmath-interval version (certify_iv.py), about 3x slower.
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
D=../data
for M in 256 128; do
  F=$D/hp_gn_coeffs_d0.08_M${M}.txt
  timeout 900 nice -n 10 python3 global_checks.py $F 1.3379 1.498 0.1599 logs/global_d0.08_M${M}.txt
  ( timeout 900 nice -n 10 python3 certify.py $F 12 30 400 0 805 logs/cert_d0.08_M${M}_part0.txt 4 ) &
  ( timeout 900 nice -n 10 python3 certify.py $F 12 30 400 805 1609 logs/cert_d0.08_M${M}_part1.txt 4 ) &
  wait
  if [ "$1" = "iv" ]; then
    ( timeout 900 nice -n 10 python3 certify_iv.py $F 12 30 400 0 805 logs/cert_iv_d0.08_M${M}_part0.txt 4 ) &
    ( timeout 900 nice -n 10 python3 certify_iv.py $F 12 30 400 805 1609 logs/cert_iv_d0.08_M${M}_part1.txt 4 ) &
    wait
  fi
done
grep -h "SUMMARY" logs/cert_*.txt
