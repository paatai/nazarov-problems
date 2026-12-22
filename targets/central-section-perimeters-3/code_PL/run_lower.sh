#!/bin/bash
# Curated by Paata Ivanisvili
# complete verification for PLANAR_LOWER.md (about 5 minutes with 4 processes). Output: out_0.txt ... out_3.txt
g++ -O3 -march=native -ffp-contract=off -DNLAM=32 -DMUSTAR=0.62 -o /tmp/lower_pl lower.cpp || exit 1
/tmp/lower_pl cells.txt   0  95 0 0.0105 0.0002  > out_0.txt &
/tmp/lower_pl cells.txt  96 209 0 0.0075 0.00005 > out_1.txt &
/tmp/lower_pl cells.txt 210 329 0 0.0075 0.00005 > out_2.txt &
/tmp/lower_pl cells.txt 330 452 0 0.0075 0.00005 > out_3.txt &
wait
grep -h "smallest slack [0-9.-]*$" out_?.txt; echo "cells accepted: $(cat out_?.txt | grep -c ' ok$') of $(( $(grep -vc '#' cells.txt) - 1 ))"
