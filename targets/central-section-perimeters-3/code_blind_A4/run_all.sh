#!/bin/bash
# compiles and runs all programs of blind_reconstruction_A4.md (one core, about 6 minutes)
set -e; cd "$(dirname "$0")"; T=$(mktemp -d); F="-std=c++17 -frounding-math -ffp-contract=off"
g++ -O2 $F -o $T/iv_test iv_test.cpp && $T/iv_test > $T/iv.txt && python3 iv_test.py $T/iv.txt
g++ -O2 $F -o $T/upper planar_upper.cpp && $T/upper > planar_upper.txt
g++ -O2 $F -o $T/lower planar_lower.cpp && $T/lower lower_targets.txt 0 > planar_lower.txt
echo "lower bounds: $(grep -c verified planar_lower.txt) cells verified, $(grep -c FAIL planar_lower.txt || true) failed"
g++ -O3 -march=native $F -o $T/check certificate_check.cpp && $T/check certificate.txt .002 2 | tee certificate_check.txt
[ "$1" = tests ] && { python3 identity_check.py | tee identity_check.txt; python3 cross_check.py $T/check | tee cross_check.txt; python3 planar_test.py | tee planar_test.txt; python3 final_scan.py 2 12000 | tee final_scan.txt; }
rm -r $T
