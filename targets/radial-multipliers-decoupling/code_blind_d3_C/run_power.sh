#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd "$(dirname "$0")"
J=40000; IT=25
for p in 1.3 1.45; do
  python3 refute_power.py ray $p 1 $J $IT
  python3 refute_power.py ray $p 1 $J $IT none 4.0
  python3 refute_power.py walk $p 1 $J $IT 0.7
  python3 refute_power.py walk $p 1 $J $IT 0.7 4.0
  python3 refute_power.py nullwalk $p 1 $J $IT 0.1
  python3 refute_power.py bundle $p 1 $J $IT 4
  python3 refute_power.py hyperbola $p 1 $J $IT 5
  python3 refute_power.py cantor $p 1 $J $IT
  python3 refute_power.py lattice2 $p 1 $J $IT 0.5
done
