#!/bin/bash
# Reproduces the finite verification.  Needs g++, python3 with numpy, scipy and python-flint.  About 4 minutes on one core.
set -e; cd "$(dirname "$0")"; F="-O2 -std=c++17 -frounding-math -ffp-contract=off"
g++ $F -o /tmp/verify_lower_B4 verify_lower.cpp; g++ $F -o /tmp/verify_point_B4 verify_point.cpp
python3 -W ignore gen_tables.py                                    # writes nodes.txt and delta_table.txt (rigorous tables)
/tmp/verify_lower_B4 lower_table.txt 0 62   > verify_lower_0_62.txt    # Proposition 4.3
/tmp/verify_lower_B4 lower_table.txt 63 126 > verify_lower_63_126.txt
/tmp/verify_point_B4 certificate.txt delta_table.txt nodes.txt > verify_point.txt   # Proposition 5.1
tail -n 1 verify_lower_0_62.txt verify_lower_63_126.txt verify_point.txt; rm -f delta_table.txt
