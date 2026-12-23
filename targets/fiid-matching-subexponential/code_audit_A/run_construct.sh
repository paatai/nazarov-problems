#!/bin/bash
# Curated by Paata Ivanisvili
# Hostile audit A of N196: run construct.cpp on finite quotients.  usage: run_construct.sh <binary> <tmpfile>
B=$1; T=$2; export OPENBLAS_NUM_THREADS=1
run() { python3 torus.py "$1" "$2" "$T" > /dev/null && echo "== $1, period $2" && nice -n 10 "$B" "$T" 1 12; }
run "triangular lattice" 60;  run "triangular lattice" 120; run "triangular lattice" 240
run "kagome = L(honeycomb), p3" 60; run "kagome = L(honeycomb), p3" 120
run "L(square lattice)" 100
run "p3, <r,t>: triangles plus lines" 100
run "Z^2 x Z/3 (triangle fibres)" 101
run "Z^2 x Z/3, (1,0,1),(0,1,1),(1,1,0)" 102
run "Z^2 x K_5" 81
run "Z^2 x C_5" 81
run "Z^2 x C_9" 61
run "Z^2 x Petersen" 60
run "Z^2[K_3]" 61
run "snub square 3.3.4.3.4 (p4)" 80
run "Z^2, (1,0),(0,1),(4,0)" 151
run "Heisenberg x,y,z" 27
run "tricosm group t,e1" 31
run "Z, +-1,+-2 (two-ended control)" 40001
run "Z x Z/3 (two-ended control)" 13001
