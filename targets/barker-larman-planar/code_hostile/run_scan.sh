#!/bin/bash
# Hostile audit scans (double precision). Output: scan_free.txt, scan_fixed.txt
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$(dirname "$0")"
S=../code_A
{
  # free w: continuation in delta at M = 32, 48, 64 (start from constructor's delta = 0.25 body)
  for M in 32 48 64; do
    prev=$S/coeffs_p1_q4_s4_M32_R3_d0.25.npy
    for d in 0.25 0.3 0.35 0.4 0.45; do
      nice -n 10 python3 gn_solver.py FREE $M 3 $d $prev /tmp/free_M${M}_d${d}.npy
      prev=/tmp/free_M${M}_d${d}.npy
    done
  done
} > scan_free.txt 2>&1
{
  # fixed w in the rho-parametrisation: c_{4k+2} = 0 (k >= 1); continuation from small delta
  for M in 32 48 64; do
    prev=none
    for d in 0.04 0.06 0.08 0.1 0.12 0.15 0.2 0.25; do
      nice -n 10 python3 gn_solver.py FIXEDW $M 3 $d $prev /tmp/fixed_M${M}_d${d}.npy
      prev=/tmp/fixed_M${M}_d${d}.npy
    done
  done
} > scan_fixed.txt 2>&1
echo DONE >> scan_fixed.txt
