#!/bin/bash
# sequential slabs, 2 worker processes each, nice 10, timeout 900 s per slab
cd "$(dirname "$0")"
run() { PYTHONPATH=. timeout 900 nice -n 10 python3 cover3.py "$@" 2; echo "slab l in [$7, $8] -> ${11} exit $?"; }
run 0 0.6 12 0 0.27 9 -0.2 0.0 4 4 cover_v3_a.txt
run 0 0.7 14 0 0.25 8 0.0 0.2 4 4 cover_v3_b.txt
run 0.25 0.5 10 0 0.07 7 -0.5 -0.2 6 4 cover_v3_c.txt
run 0 0.75 15 0 0.24 8 0.2 0.5 3 4 cover_v3_d.txt
run 0 0.75 15 0 0.22 8 0.5 1.0 4 4 cover_v3_e.txt
