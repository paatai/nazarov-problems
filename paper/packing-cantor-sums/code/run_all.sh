#!/bin/bash
# Regenerates every *_output.txt file in this directory (single-threaded).
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
python3 bb.py irr1 1 30 > bb_irr1_output.txt
python3 bb.py irr3 1 22 > bb_irr3_output.txt
python3 bb.py irr5 1 20 > bb_irr5_output.txt
python3 bb.py irr6 1 14 > bb_irr6_output.txt
python3 bb.py near 1 24 > bb_near_output.txt
python3 corr.py irr1 rat1 near irr3 > corr_irr1_rat1_near_irr3_output.txt
python3 corr.py irr2 rat2 crit > corr_irr2_rat2_crit_output.txt
python3 ld.py irr1 26 400 > ld_irr1_output.txt
python3 ld.py irr6 16 300 > ld_irr6_output.txt
python3 ld.py rat2 12 300 > ld_rat2_output.txt
python3 ld.py crit 14 300 > ld_crit_output.txt
python3 phi_check.py crosscheck > phi_check_crosscheck_output.txt
python3 phi_check.py theoremA > phi_check_theoremA_output.txt
python3 phi_deep.py > phi_deep_output.txt
python3 derivative_check.py > derivative_check_output.txt
python3 transv_check.py > transv_check_output.txt
python3 transv_flags.py > transv_flags_output.txt
