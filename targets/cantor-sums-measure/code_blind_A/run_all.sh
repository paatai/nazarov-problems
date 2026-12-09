#!/bin/bash
# Reproduce every output in this folder (single-threaded, nice 10). Total run time about 4 minutes.
set -e
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
C=../code_A/cert_02826_03755.json
C6=../code_A/cert_02826_03755_m6.json
N="nice -n 10 python3"
$N facts.py > facts.txt
$N blind_check.py $C --mode dec > check_main_dec.txt
$N blind_check.py $C --mode bin > check_main_bin.txt
$N blind_check.py $C6 --mode dec > check_m6_dec.txt
$N blind_check.py $C6 --mode bin > check_m6_bin.txt
$N blind_check.py $C6 --mode dec --box 1/10000000 > box_m6_dec.txt
$N blind_check.py $C6 --mode bin --box 1/10000000 > box_m6_bin.txt
$N blind_check.py $C --mode dec --box 1/10000000 > box_main_dec.txt
$N negative_controls.py > negative_controls.txt
$N consistency_cover.py $C 7 9 > consistency_main_7_9.txt
$N consistency_cover.py $C6 7 9 > consistency_m6_7_9.txt
$N consistency_cover.py $C 8 10 > consistency_main_8_10.txt
$N consistency_cover.py $C 9 12 multi > consistency_main_9_12_multi.txt
$N level_cover.py 10 13 > level_cover.txt
$N gap_scales.py > gap_scales.txt
$N chain_follow.py $C 400 30 > chain_follow_main_400x30.txt
$N chain_follow.py $C6 100 25 > chain_follow_m6.txt
rm -rf __pycache__
echo ALL-DONE
