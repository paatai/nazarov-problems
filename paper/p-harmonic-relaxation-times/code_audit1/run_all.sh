#!/bin/bash
# one process at a time; output in results.txt
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1; : > results.txt
for f in check_lemma71 check_stability check_lower_bounds check_random_order; do echo "### $f.py" >> results.txt; nice -n 10 python3 -u $f.py >> results.txt 2>&1; done
B=$(mktemp -d); gcc -O2 -o $B/a check_accordion.c -lm && { echo "### check_accordion.c" >> results.txt; nice -n 10 $B/a >> results.txt 2>&1; }; rm -rf $B; echo finished >> results.txt
