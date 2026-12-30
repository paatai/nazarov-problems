#!/bin/bash
# Curated by Paata Ivanisvili
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for a in "21 none 6" "27 R2 8" "27 R3 12" "31 R4 12" "31 R5 12" "35 R6 12" "35 R7 12" "31 S4 12" "31 D2 12" "35 T 12" "35 M3 12" "35 M5 12" "39 M7 12" "35 M4 12"; do
 set -- $a
 nice -n 10 python3 sphere_lm.py $1 $2 2.0 $3 100 | awk '{print $1,$2,$3,$4,$5,$6,$7,$8,$9}' | sort -t= -k2 -g | tail -n +1 | grep -E "^L|f=" | sort -k4 | head -5
done
