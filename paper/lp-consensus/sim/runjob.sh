#!/bin/bash
# One line of jobs.txt: n run_first run_count base hub0 mode tag.
# Build first:  gcc -O2 -march=native -o broom_sim broom_sim.c -lm
# Run all:      mkdir -p out && xargs -P "$(nproc)" -L 1 ./runjob.sh < jobs.txt
set -e
cd "$(dirname "$0")"
read -r n f c base hub mode tag <<< "$*"
out=out/${tag}_n${n}_${mode}_r${f}.txt
./broom_sim $n $f $c $base $hub $mode > $out.part && mv $out.part $out
