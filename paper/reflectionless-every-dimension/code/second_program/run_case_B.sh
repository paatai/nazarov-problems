#!/bin/bash
# Curated by Paata Ivanisvili
# Second program, case (B): compiles and runs everything in the folder new_logs_B.  About 40 minutes of processor time.
cd "$(dirname "$0")"; mkdir -p new_logs_B; F="-O3 -march=native -ffp-contract=off -fopenmp"
g++ $F -o new_logs_B/verify2 case_B/verify2.cpp && g++ $F -o new_logs_B/limits2 case_B/limits2.cpp || exit 1
{ for g in B2 B3; do if [ $g = B2 ]; then ns=8; else ns=4; fi
  for j in 0 a b i; do if [ $j = 0 ]; then r=3; K=99; else r=1; K=131; fi; D=../data/${g}_$j.txt
    new_logs_B/verify2 $D 0 -100 -0.6875 $ns 0 $ns 1e-7 18 0.0625 99
    new_logs_B/verify2 $D $r -40 -0.6875 $ns 0 $ns 1e-7 18 0.0625 $K
    new_logs_B/verify2 $D 2 -0.75 40 $ns 0 $ns 1e-7 18 0.0625 99
  done; done; } > new_logs_B/log_K4.txt
# one period near 0, with the margins of the paper
{ while read f m ns; do new_logs_B/verify2 ../data/$f.txt 1 -40 -39.4375 $ns 0 $ns $m 18 0.0625 131; done <<END
B2_a 0.00045 64
B2_b 0.0263 64
B2_i 0.7005 64
B3_a 0.00195 32
B3_b 0.0385 32
B3_i 0.7205 32
END
} > new_logs_B/log_period2.txt
{ new_logs_B/limits2 ../data B2 32; new_logs_B/limits2 ../data B3 16; } > new_logs_B/log_limits2.txt
grep -c "ALL OK" new_logs_B/*.txt; grep -h "NOT VERIFIED" new_logs_B/*.txt; echo finished
