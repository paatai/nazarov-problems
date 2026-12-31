#!/bin/bash
# Curated by Paata Ivanisvili
# run_own_check.sh : the integrator's check of the computer part of the blind proof (about 80 seconds); needs gcc; writes into the present folder
set -e; cd "$(dirname "$0")"; F="-O2 -frounding-math -fno-math-errno -ffp-contract=off -msse2 -mfpmath=sse -I../code_audit"
for p in check_levels_X phi_table elimination; do gcc $F $p.c -o $p.out -lm; done
./check_levels_X.out; ./phi_table.out 1e-4 1.05 .01 1.05 .405 1.05 > phi_own_new.txt; cmp phi_own_new.txt phi_own.txt && echo "table identical with phi_own.txt"
./elimination.out phi_own.txt 170 | tail -n 1; rm -f *.out phi_own_new.txt
