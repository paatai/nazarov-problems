#!/bin/bash
while pgrep -f run_ring_B.sh > /dev/null; do sleep 20; done
OPENBLAS_NUM_THREADS=1 python3 leak.py > leak.out 2>&1
