#!/bin/bash
# Curated by Paata Ivanisvili
# Second program, case (A): compiles and runs everything in the folder new_logs_A.  About 10 minutes of processor time.
cd "$(dirname "$0")"; mkdir -p new_logs_A; F="-O3 -march=native -ffp-contract=off -fopenmp"
g++ $F -o new_logs_A/verify case_A/verify.cpp && g++ $F -o new_logs_A/limits case_A/limits.cpp || exit 1
{ for f in a b c d; do D=../data/cert_$f.txt
  new_logs_A/verify $D 0 -46.0625 -0.6875 4 0 4 1e-7 18 0.0625
  new_logs_A/verify $D 1 -27.6875 -0.6875 4 0 4 1e-7 18 0.0625
  new_logs_A/verify $D 2 -0.75 23.0625 4 0 4 1e-7 18 0.0625
done; } > new_logs_A/log_verify.txt
{ for f in a b c d; do new_logs_A/verify ../data/cert_$f.txt 1 -27.6875 -27.125 4 0 4 5e-4 18 0.0625; done; } > new_logs_A/log_period_near_0.txt
new_logs_A/limits ../data/cert_a.txt ../data/cert_b.txt ../data/cert_c.txt ../data/cert_d.txt > new_logs_A/log_limits.txt
grep -c "ALL OK" new_logs_A/log_verify.txt new_logs_A/log_period_near_0.txt; grep -h "NOT VERIFIED" new_logs_A/*.txt; echo finished
