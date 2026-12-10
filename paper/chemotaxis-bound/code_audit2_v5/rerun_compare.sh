#!/bin/bash
# Paper audit 2 (v5): rerun the v5 scripts of code/ on one thread in a scratch
# copy and compare with the stored outputs, ignoring the "(Ns)" timing stamps
# and the real/user/sys lines that code/README.txt says are in the stored files.
# Usage: bash rerun_compare.sh [path/to/code]
set -u
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
CODE=${1:-$(cd "$(dirname "$0")/../code" && pwd)}
W=$(mktemp -d /tmp/audit2v5_rerun_XXXX)
cp -r "$CODE/exponent" "$CODE/exponent_indep" "$CODE/exponent_blind" "$W/"
run() {  # run <dir> <stored output> <command...>
  local d=$1 out=$2; shift 2
  local s=$(date +%s)
  (cd "$W/$d" && timeout 300 "$@" > "new_$out" 2>> "$W/stderr.txt")
  local rc=$? e=$(date +%s)
  local norm='s/([0-9.]*s)//g; /^real\|^user\|^sys/d; /^$/d'
  if diff <(sed "$norm" "$W/$d/$out") <(sed "$norm" "$W/$d/new_$out") > /dev/null; then r=identical; else r=DIFFERENT; fi
  echo "$d/$out: rc=$rc, $((e - s)) s, $r"
}
run exponent constants_E_out.txt python3 constants_E.py
run exponent_indep e4_green_out.txt python3 e4_green.py
run exponent_indep peaks_100_out.txt python3 peaks_bdf2.py 100 0.0005 7.5 8 8.5 9 9.5
run exponent_indep peaks_400_out.txt python3 peaks_bdf2.py 400 0.00025 17 18 18.5 19 19.5 20 21
run exponent_indep peaks_1600_out.txt python3 peaks_bdf2.py 1600 0.00025 35 36 37 37.5 38 38.5 39 40
run exponent_indep peaks_1600_refine_out.txt python3 peaks_bdf2.py 1600 0.00025 39.25 39.5 39.75
run exponent_indep peaks_1600_dt_out.txt python3 peaks_bdf2.py 1600 0.000125 39 39.5
run exponent_blind out_r3.txt bash -c 'python3 r3_r4_check.py r3 100 1; python3 r3_r4_check.py r3 400 1; python3 r3_r4_check.py r3 100 2; python3 r3_r4_check.py r3 400 2'
run exponent_blind out_r4.txt bash -c 'python3 r3_r4_check.py r4; echo DONE'
echo "scratch dir: $W"
