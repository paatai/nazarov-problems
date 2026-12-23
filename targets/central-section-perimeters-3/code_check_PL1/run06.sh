#!/bin/bash
# Curated by Paata Ivanisvili
# The level 0.06 (Theorem PL (a) as stated).  bash run06.sh   (about 11 minutes of processor time)
# Coarse runs, then one finer run on the cells that are left (out/e06_high_left1.txt); out/e06_low_left.txt and out/e06_high_left2.txt have to be empty.
# arguments of pl_refine: E dphi drho dbeta part nparts verbose rho_min rho_max b1 dR boxin|- boxout
X=${TMPDIR:-/tmp}/pl_refine_final; g++ -O3 -march=native -ffp-contract=off -std=c++17 -frounding-math -fno-fast-math -o $X pl_refine.cpp -lflint -lm || exit 1
mkdir -p out
$X 0.06 0.026 0.01 0.02 0 1 0 0.56 1.08 1e-4 0.02 - out/e06_low_left.txt > out/e06_low.txt
$X 0.06 0.026 0.0025 0.02 0 1 0 1.08 1.2114 1e-4 0.02 - out/e06_high_left1.txt > out/e06_high1.txt
$X 0.06 0.018 0.00125 0.01 0 1 0 1.08 1.2114 5e-5 0.01 out/e06_high_left1.txt out/e06_high_left2.txt > out/e06_high2.txt
grep -h "part" out/e06_*.txt; wc -l out/e06_*left*.txt
