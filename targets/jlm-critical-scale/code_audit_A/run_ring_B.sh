#!/bin/bash
R=/tmp/aud076b/ring
for t in 2 8 32; do $R 1 5 $t 48000 21; $R 1 5 -$t 48000 22; $R 0 5 $t 48000 23; done
for t in 2 8 32; do $R 1 20 $t 10000 31; $R 1 20 -$t 10000 32; $R 0 20 $t 10000 33; done
