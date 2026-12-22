#!/bin/bash
# Curated by Paata Ivanisvili
# Proof of (P-lower) with e = 0.10: every cell has to be accepted.  bash run.sh   (about 15 minutes of processor time; three independent parts)
X=${TMPDIR:-/tmp}/pl_check_final; g++ -O3 -march=native -ffp-contract=off -std=c++17 -frounding-math -fno-fast-math -o $X pl_check.cpp -lflint -lm || exit 1
mkdir -p out
$X 0.10 0.026 0.0025 0.02 0 1 0 1.08 1.2114 - 1e-4 > out/e10_high.txt
$X 0.10 0.026 0.01 0.02 0 2 0 0.56 1.08 - 1e-4 > out/e10_low_0.txt &
$X 0.10 0.026 0.01 0.02 1 2 0 0.56 1.08 - 1e-4 > out/e10_low_1.txt
wait; grep -h "part" out/e10_*.txt
