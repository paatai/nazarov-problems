#!/usr/bin/env bash
# Auditor 2 (v2): rerun the scripts of paper/turan-small-sets/code/ on a copy in /tmp
# (constants.py and worst_case.py write next to themselves), two single-threaded chains,
# each command under nice -n 10 and timeout 600.  Usage: bash rerun.sh
set -u
SRC=/workspace/paper/turan-small-sets/code
WORK=/tmp/rerun_v2
rm -rf "$WORK" && mkdir -p "$WORK/out" && cp -r "$SRC" "$WORK/code"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONWARNINGS=default
cd "$WORK/code"

run() {  # run <outfile> <args...>
  local out=$1; shift
  local t0=$(date +%s)
  nice -n 10 timeout 600 python3 "$@" > "$WORK/out/$out" 2>&1
  local rc=$?
  echo "$out: exit $rc, $(( $(date +%s) - t0 )) s  [python3 $*]" >> "$WORK/out/_times.txt"
}

chainA() {
  run lemma_g_mc.txt lemma_g_mc.py
  run r1_gauss.txt r1_gauss.py
  run vw_poly.txt vw_count.py poly
  run vw_exp.txt vw_count.py exp
  run vw_lat.txt vw_count.py lat
  run vw_adv.txt vw_adversarial.py 3000
  run zeros_expect.txt zeros_expect.py
  run constants_stdout.txt constants.py
  run search_demo.txt search.py 0.02
}

chainB() {
  run thp_44.txt theorem_p_check.py 4 4 0.05 20 80 320 1280
  run thp_66.txt theorem_p_check.py 6 6 0.05 30 120 480 1920
  run thp_88.txt theorem_p_check.py 8 8 0.05 40 160 640
  run ver_44_320.txt verify_ratio.py 4 4 0.05 320
  run ver_66_30.txt verify_ratio.py 6 6 0.05 30
  run ver_66_480.txt verify_ratio.py 6 6 0.05 480
  run worst_case_stdout.txt worst_case.py
}

chainA & chainB &
wait
echo ALL_DONE >> "$WORK/out/_times.txt"
