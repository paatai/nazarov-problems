#!/bin/bash
# Curated by Paata Ivanisvili
# Adversarial search with adjoint.c (evidence only); output: adjoint.txt
gcc -O3 -march=native -ffast-math -o /tmp/work/adjoint adjoint.c -lm
echo "Adversarial search: largest window excess sum u_k^2 - n and largest inflow excess found by gradient ascent"
for T in 12 25 50; do for n in 1 2 4 8 16 32; do nice -n 10 /tmp/work/adjoint 0 $n $((n+20)) $T 24 1500 $n 2>/dev/null; done; done
for T in 100; do for n in 8 32 64 128; do nice -n 10 /tmp/work/adjoint 0 $n $((n+40)) $T 12 1500 $n 2>/dev/null; done; done
for T in 5 10 20 40 80 160; do nice -n 10 /tmp/work/adjoint 1 0 0 $T 24 2000 3 2>/dev/null; done
