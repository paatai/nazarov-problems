#!/bin/bash
# Curated by Paata Ivanisvili
# Repeats the finite verifications of the paper (Propositions 5.3 and 6.1): a few minutes of processor time.
# Needs g++ (x86-64, C++17) and python3 with python-flint.  The three lines printed at the end must begin with "VERIFIED".
set -e
cd "$(dirname "$0")"
FLAGS="-O2 -std=c++17 -frounding-math -ffp-contract=off"
g++ $FLAGS -o verify_lower verify_lower.cpp
g++ $FLAGS -o verify_point verify_point.cpp
python3 gen_tables.py | tee gen_tables.out                                  # writes nodes.txt and tables.txt
./verify_lower lower_table.txt 0 62   > verify_lower_1.out & P1=$!          # Proposition 5.3
./verify_lower lower_table.txt 63 126 > verify_lower_2.out & P2=$!
wait $P1; wait $P2
./verify_point certificate.txt tables.txt nodes.txt > verify_point.out      # Proposition 6.1
tail -q -n 1 verify_lower_1.out verify_lower_2.out verify_point.out
rm -f verify_lower verify_point nodes.txt tables.txt
