#!/bin/bash
# Curated by Paata Ivanisvili
# Second proof of the table of Proposition 5.3 (own_lower.cpp).  bash run_own_lower.sh   (about 20 minutes of processor time)
# own_lower_left3.txt (rho_0 <= 1), own_lower_left5.txt (1 <= rho_0 <= 1.1) and own_lower_left4.txt (rho_0 >= 1.1, after two refinements) have to be empty.
# arguments: E dphi drho dbeta part nparts verbose rho_min rho_max b1 dR boxin|- boxout
X=${TMPDIR:-/tmp}/own_lower_x; g++ -O3 -march=native -ffp-contract=off -std=c++17 -frounding-math -fno-fast-math -o $X own_lower.cpp -lflint -lm || exit 1
$X 0 0.026 0.0025 0.02 0 1 0 1.1 1.2114 1e-4 0.02 - own_lower_left1.txt > own_lower_1.txt
$X 0 0.018 0.00125 0.01 0 1 0 1.1 1.2114 5e-5 0.01 own_lower_left1.txt own_lower_left2.txt > own_lower_2.txt
$X 0 0.013 0.0005 0.01 0 1 0 1.1 1.2114 2e-5 0.005 own_lower_left2.txt own_lower_left4.txt > own_lower_4.txt
$X 0 0.026 0.0051 0.02 0 1 0 0.57 1.0 1e-4 0.02 - own_lower_left3.txt > own_lower_3.txt
$X 0 0.026 0.0051 0.02 0 1 0 1.0 1.1 1e-4 0.02 - own_lower_left5.txt > own_lower_5.txt
grep -h "^part" own_lower_[1-5].txt
