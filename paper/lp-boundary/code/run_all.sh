#!/bin/sh
# Reproduces every out_*.txt file in this directory (Python 3, numpy, numba; 8 threads).
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 experiments.py p2
python3 experiments.py cycle
python3 experiments.py scale 2.5
python3 experiments.py scale 3
python3 experiments.py scale 4
python3 experiments.py const 3
python3 experiments.py bdry 3
