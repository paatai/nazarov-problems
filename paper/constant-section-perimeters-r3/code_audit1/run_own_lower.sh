#!/bin/bash
# Curated by Paata Ivanisvili
# second proof of Proposition 5.3 (own_lower.cpp).  The last file own_lower_left2.txt has to be empty.
X=${TMPDIR:-/tmp}/own_lower_x; g++ -O3 -march=native -ffp-contract=off -std=c++17 -frounding-math -fno-fast-math -o $X own_lower.cpp -lflint -lm || exit 1
$X 0 0.026 0.0025 0.02 0 1 0 1.1 1.2114 1e-4 0.02 - own_lower_left1.txt | grep -v FAIL > own_lower_1.txt
$X 0 0.018 0.00125 0.01 0 1 0 1.1 1.2114 5e-5 0.01 own_lower_left1.txt own_lower_left2.txt > own_lower_2.txt
$X 0 0.026 0.005 0.02 0 1 0 0.57 1.1 1e-4 0.02 - own_lower_left3.txt > own_lower_3.txt
