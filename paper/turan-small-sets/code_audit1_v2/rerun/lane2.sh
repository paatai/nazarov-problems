#!/bin/bash
cd /tmp/audit1v2_code
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
run() { name=$1; shift; s=$(date +%s); nice -n 10 timeout 600 "$@" > rerun/$name.txt 2> rerun/$name.err; echo "$name exit=$? secs=$(( $(date +%s)-s ))" >> rerun/lane2.log; }
run vw_poly python3 vw_count.py poly
run vw_exp python3 vw_count.py exp
run vw_lat python3 vw_count.py lat
run thp_66 python3 theorem_p_check.py 6 6 0.05 30 120 480 1920
run thp_88 python3 theorem_p_check.py 8 8 0.05 40 160 640
run ver_66_30 python3 verify_ratio.py 6 6 0.05 30
run constants python3 constants.py
echo DONE >> rerun/lane2.log
