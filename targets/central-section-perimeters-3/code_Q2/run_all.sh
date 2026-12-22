#!/bin/bash
# Curated by Paata Ivanisvili
# proves (Q0),(Q1),(Q2) for the lines of the table in Q_CHECK.md, Section 1
cd "$(dirname "$0")"; B=${B:-/tmp/qcheck_bin}; g++ -O3 -march=native -frounding-math -ffp-contract=off -o $B qcheck.cpp || exit 1
$B certificate_Q_author.txt lower_table_62.txt 0.02 0.62 0 1 0.002 > run_author.out; tail -n 4 run_author.out
$B certificate_56a.txt lower_target_56.txt 0.04 0.56 0 1 0.002 > run_56a.out; tail -n 4 run_56a.out
$B certificate_56b.txt lower_target_56.txt 0.06 0.56 0 1 0.002 > run_56b.out; tail -n 4 run_56b.out
$B certificate_56c.txt lower_target_56.txt 0.08 0.56 0 1 0.002 > run_56c.out; tail -n 4 run_56c.out
$B certificate_56d.txt lower_target_56.txt 0.10 0.56 0 1 0.0002 > run_56d.out; tail -n 4 run_56d.out
