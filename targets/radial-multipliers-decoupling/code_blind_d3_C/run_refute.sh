#!/bin/bash
# Refutation tests for the discrete inequality in R^3 (one process, nice)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd "$(dirname "$0")"
S=40000
for p in 1.2 1.3 1.45; do
  python3 refute_mc.py ray $p 1 $S
  python3 refute_mc.py ray $p 1 $S none 4.0
  python3 refute_mc.py bundle $p 1 $S 9
  python3 refute_mc.py bundle $p 1 $S 25
  python3 refute_mc.py hyperbola $p 1 $S 1
  python3 refute_mc.py hyperbola $p 1 $S 10
  python3 refute_mc.py walk $p 1 $S 0.7
  python3 refute_mc.py walk $p 1 $S 1.4
  python3 refute_mc.py nullwalk $p 1 $S 0.05
  python3 refute_mc.py nullwalk $p 1 $S 0.3
  python3 refute_mc.py cantor $p 1 $S
  python3 refute_mc.py cantor3 $p 1 $S
  python3 refute_mc.py lattice2 $p 1 $S 0.3
  python3 refute_mc.py lattice2 $p 1 $S 1.5
done
