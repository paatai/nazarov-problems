#!/bin/bash
# gcc -O3 -march=native -ffast-math -o /tmp/aud076b/ring ring.c -lm ; usage: run_ring.sh "theta list" seed
R=/tmp/aud076b/ring
for t in $1; do for x in "5 60000" "10 30000" "20 15000"; do set -- $x
  $R 0 $1 $t $2 31; $R 1 $1 $t $2 32; $R 1 $1 -$t $2 33; done; done
