#!/bin/bash
# sequential runs, 2 worker processes each, nice 10, timeout <= 900 s per run
cd "$(dirname "$0")"
g() { PYTHONPATH=. timeout 900 nice -n 10 python3 cover4.py grid "$@" 2; echo "grid l in [$7, $8] -> ${11} exit $?"; }
r() { PYTHONPATH=. timeout 600 nice -n 10 python3 cover4.py refine 3 "$1" 2 "$2"; echo "refine $2 -> $1 exit $?"; }
g 0 0.75 15 0 0.24 8 0.2 0.5 3 4 cover_v4_d.txt
r cover_v4_rb.txt cover_v3_b.txt
r cover_v4_ra.txt cover_v3_a.txt
g 0 0.75 15 0 0.22 8 0.5 1.0 4 4 cover_v4_e.txt
r cover_v4_rc.txt cover_v3_c.txt
