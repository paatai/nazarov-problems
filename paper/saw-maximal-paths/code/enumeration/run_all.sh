#!/bin/bash
# Runs the experiments of constructor_B.md §4; raw output goes to /tmp/nh (not kept), summaries via summarize.py.
set -e
mkdir -p /tmp/nh
gcc -O2 -march=native -o /tmp/nham "$(dirname "$0")/nham.c"
{
  # E1: exhaustive hole sets, square boxes, source at a corner (c) or near the centre (m)
  for h in 0 1 2 3 4; do echo "exh 5 5 0 0 $h e1_5c_h$h"; echo "exh 5 5 2 2 $h e1_5m_h$h"; done
  for h in 0 1 2 3; do echo "exh 6 6 0 0 $h e1_6c_h$h"; echo "exh 6 6 2 2 $h e1_6m_h$h"; done
  echo "exh 7 7 0 0 1 e1_7c_h1"; echo "exh 7 7 3 3 1 e1_7m_h1"
  # E2: i.i.d. holes with density p
  for p in 0.05 0.1 0.2 0.3; do
    echo "rand 6 6 0 0 $p 400 11 e2_6c_p$p"; echo "rand 6 6 2 2 $p 400 12 e2_6m_p$p"
  done
  for p in 0.05 0.1 0.2; do
    echo "rand 7 7 0 0 $p 60 13 e2_7c_p$p"; echo "rand 7 7 3 3 $p 60 14 e2_7m_p$p"
  done
  # E3: strips of width 3 with i.i.d. holes
  for p in 0.02 0.05 0.1; do echo "rand 3 16 0 0 $p 200 15 e3_3x16_p$p"; done
} | xargs -P 8 -L 1 bash -c 'out="${@: -1}"; set -- "${@:1:$#-1}"; /tmp/nham "$@" > /tmp/nh/$out.txt' _
echo done
