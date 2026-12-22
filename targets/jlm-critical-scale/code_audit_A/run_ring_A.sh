#!/bin/bash
# gcc -O3 -march=native -ffast-math -o /tmp/aud076b/ring ring.c -lm
R=/tmp/aud076b/ring
for t in 0.5 1 2 4 8 16 32 50; do $R 0 10 $t 24000 11; done
for t in 0.5 1 2 4 8 16 32 50; do $R 1 10 $t 24000 12; $R 1 10 -$t 24000 13; done
