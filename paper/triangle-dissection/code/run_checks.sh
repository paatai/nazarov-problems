#!/bin/bash
# Reruns of the small checks quoted in the paper, from a fresh copy of code/ in a temporary directory:
# CNF regeneration and md5 comparison (both encodings, side 7 and side 11, with the blind case splits), the exact
# checkers on the calibration dissections (with negative tests), and the corner tests for the 24 heptiamonds.
# One thread, nice -n 10, a 15-minute limit per step.  No SAT solver run, no proof.
# usage: bash run_checks.sh        (writes rerun_log.txt next to this script)
HERE=$(cd "$(dirname "$0")" && pwd)
W=$(mktemp -d /tmp/tri-paper-rerun-XXXXXX)
cp -r "$HERE/code_A" "$HERE/code_hostile_A" "$HERE/code_blind_A" "$HERE/rerun_helpers.py" "$W/"
rm -f "$W/code_A/wedge7_log.txt"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 RERUN_TMP=$W
LOG=$HERE/rerun_log.txt
echo "rerun started $(date -u +%FT%TZ) in $W; $(python3 --version 2>&1); python-sat $(python3 -c 'import pysat; print(pysat.__version__)')" > "$LOG"
step() {
  local label=$1 dir=$2; shift 2
  local t0 t1 out rc
  t0=$(date +%s.%N)
  out=$(cd "$W/$dir" && nice -n 10 timeout 900 "$@" 2>&1); rc=$?
  t1=$(date +%s.%N)
  printf '== %s [exit %d, %s s]\n%s\n' "$label" "$rc" "$(awk -v a="$t0" -v b="$t1" 'BEGIN { printf "%.1f", b - a }')" "$out" >> "$LOG"
}
H="python3 rerun_helpers.py"
# 1. main encoding: the six certified CNFs
step "cnf_A unit 7 7" . $H cnf_A 7 7 unit
step "cnf_A bary 7 7" . $H cnf_A 7 7 bary
step "cnf_A bary 7 14" . $H cnf_A 7 14 bary
step "cnf_A bary 7 21" . $H cnf_A 7 21 bary
step "cnf_A bary 7 42" . $H cnf_A 7 42 bary
step "cnf_A unit 11 11" . $H cnf_A 11 11 unit
# 2. blind encoding: R1 (v1, v2) and the case splits of R2, R3
step "cnf_B unit 7 7 v1" . $H cnf_B unit 7 7 6a3fb8b7b03007d8263b45ec2e6d247c --no-anchor
step "cnf_B unit 7 7 v2" . $H cnf_B unit 7 7 8c0d334b34df70454381fabb3ea62ed5
step "cases_B bary 7 7" . $H cases_B bary 7 7 b77_md5.txt b03e4780cbd90beb65d81ee04d9cdeaa
step "cases_B bary 7 42" . $H cases_B bary 7 42 b7_42_md5.txt a80554660797eed6c466b66cbdf8452b
step "cases_B bary 7 14" . $H cases_B bary 7 14 b7_14_md5.txt 2e5864606ac9f20eea45dd5e54901024
step "cases_B bary 7 21" . $H cases_B bary 7 21 b7_21_md5.txt 11d7a61ced840b24ba6f39b7482c2b89
step "cases_B unit 11 11" . $H cases_B unit 11 11 u11_md5.txt 6ea7f7229742e911297d2a3a3dcb9ae8
# 3. exact checkers on the calibration dissections
step "counts of pieces and isometries" . $H counts
for f in sol_s5_n5_bary.json sol_s5_n10_bary.json sol_s5_n15_bary.json sol_s5_n30_bary.json sol_s5_n15_bary_c3_0.json; do
  step "check_exact.py $f" code_A python3 check_exact.py "$f"
done
step "test_check_exact.py (acceptance and negative tests)" code_hostile_A python3 test_check_exact.py
step "blind check.py sols/*.json" code_blind_A bash -c 'python3 check.py sols/*.json'
# 4. corner tests for the 24 heptiamonds (r = 7) and the blind tiling CNFs of the two survivors
step "wedge_test.py 7 7" code_A python3 wedge_test.py 7 7
step "my_corner_test.py 7 7" code_hostile_A python3 my_corner_test.py 7 7
step "blind corner test (iamonds.py), r <= 7" . $H corner_B
step "blind tiling CNFs, straight and zigzag heptiamonds, L = 7..42" . $H r6_cnf
rm -rf "$W"
echo "rerun finished $(date -u +%FT%TZ)" >> "$LOG"
