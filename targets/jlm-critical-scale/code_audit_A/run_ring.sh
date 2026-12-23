#!/bin/bash
# gcc -O3 -march=native -ffast-math -o /tmp/aud076b/ring ring.c -lm ; usage: run_ring.sh "r:sweeps ..." "theta list"
R=/tmp/aud076b/ring
for x in $1; do for t in $2; do r=${x%:*}; s=${x#*:}; $R 0 $r $t $s 31; $R 1 $r $t $s 32; $R 1 $r -$t $s 33; done; done
