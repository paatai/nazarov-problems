#!/bin/bash
cd /tmp/audit1v2_code
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
run() { name=$1; shift; s=$(date +%s); nice -n 10 timeout 600 "$@" > rerun/$name.txt 2> rerun/$name.err; echo "$name exit=$? secs=$(( $(date +%s)-s ))" >> rerun/lane1.log; }
run lemma_g_mc python3 lemma_g_mc.py
run r1_gauss python3 r1_gauss.py
run zeros_expect python3 zeros_expect.py
run vw_adv python3 vw_adversarial.py 3000
run thp_44 python3 theorem_p_check.py 4 4 0.05 20 80 320 1280
run ver_44_320 python3 verify_ratio.py 4 4 0.05 320
run ver_66_480 python3 verify_ratio.py 6 6 0.05 480
echo DONE >> rerun/lane1.log
