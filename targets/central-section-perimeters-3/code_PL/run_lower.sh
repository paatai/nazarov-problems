#!/bin/bash
# Curated by Paata Ivanisvili
# complete verification for PLANAR_LOWER.md.  run_lower.sh a : Theorem PL (a), output out56_?.txt;  run_lower.sh b : Theorem PL (b), output out_?.txt
# arguments of the program: table, first and last cell of rho_0, required slack, largest node spacing, smallest width of a cell of R
X=/tmp/lower_pl_$1
if [ "$1" = a ]; then
  g++ -O3 -march=native -ffp-contract=off -DNLAM=32 -DMUSTAR=0.56 -o $X lower.cpp || exit 1
  $X cells_56.txt   0  59 0 0.0105 0.0002 > out56_0.txt &
  $X cells_56.txt  60 139 0 0.0105 0.0002 > out56_1.txt &
  $X cells_56.txt 140 290 0 0.0105 0.0001 > out56_2.txt &
  wait; O="out56_?.txt"; T=cells_56.txt
else
  g++ -O3 -march=native -ffp-contract=off -DNLAM=32 -DMUSTAR=0.62 -o $X lower.cpp || exit 1
  $X cells.txt   0  95 0 0.0105 0.0002  > out_0.txt &
  $X cells.txt  96 209 0 0.0075 0.00005 > out_1.txt &
  $X cells.txt 210 329 0 0.0075 0.00005 > out_2.txt &
  $X cells.txt 330 451 0 0.0075 0.00005 > out_3.txt &
  wait; O="out_?.txt"; T=cells.txt
fi
grep -h "smallest slack [0-9.-]*$" $O; echo "cells accepted: $(cat $O | grep -c ' ok$') of $(( $(grep -vc '#' $T) - 1 ))"
