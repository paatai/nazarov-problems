#!/usr/bin/env bash
# Replays every computer-assisted step of the paper; run from this directory:  bash replay.sh
# Requires Python 3 with numpy, scipy, mpmath and python-flint (tested: Python 3.12.3, numpy 2.5.5, scipy 1.18.1,
# mpmath 1.3.0, python-flint 0.9.0).  upper_verify.py and negtest_full.py use 8 worker processes.
# Each output goes to out_*.txt; wall-clock times are appended to timings.txt.
cd "$(dirname "$0")"
: > timings.txt
run() {
  local out=$1; shift
  local t0 t1
  t0=$(date +%s.%N)
  "$@" > "$out" 2>&1
  t1=$(date +%s.%N)
  awk -v a="$t0" -v b="$t1" -v o="$out" -v c="$*" 'BEGIN{printf "%-26s %8.1f s   %s\n", o, b-a, c}' >> timings.txt
}
# Theorem A (lower bound): replay of the certificate from its initial state
run out_check_lower.txt        python3 check_lower.py rf2f.npz
# Theorem C (upper bound, conditional): U(x) = W((1-2^-21) x) is a supersolution
run out_upper_verify_p21.txt   python3 upper_verify.py rf2f.npz 21 14 192
# enclosures W(x) <= B(x) <= W(lam x) at sample points, and kink listing (numerical)
run out_structure_p21.txt      python3 structure.py rf2f.npz 21
# the same enclosures, rounded outward to the decimals quoted in the paper
run out_enclosure_table.txt    python3 enclosure_table.py rf2f.npz 21
# explicit constants (ball arithmetic)
run out_constants.txt          python3 constants.py
# negative controls
run out_negclaim.txt           bash -c 'for p in 21 30 34; do python3 negclaim.py rf2f.npz $p; done'
run out_negtest_p34.txt        python3 negtest_full.py rf2f.npz 34 192 30000
# floating-point cross-checks of the verifier (evidence only)
run out_selftest1.txt          python3 upper_selftest.py rf2f.npz 21 14
run out_range_recheck.txt      python3 range_recheck.py out_selftest1.txt rf2f.npz 21 14
run out_selftest2.txt          python3 upper_selftest2.py
run out_selftest3.txt          python3 upper_selftest3.py
run out_selftest4.txt          python3 upper_selftest4.py rf2f.npz 21 14
# numerical evidence on the structure of B on (1, sqrt3)
run out_survey.txt             python3 structure_survey.py rf2f.npz 0.01
rm -f survey_rows.npy
run out_chain.txt              python3 chain_value.py
# control: the verifier does not certify the same W at p = 22 (about 10 minutes on 8 cores)
run out_upper_verify_p22.txt   python3 upper_verify.py rf2f.npz 22 14 192
# p = 22: certified violation of the Bellman inequality (ball arithmetic); the failed boxes of the first strip
# lie in the region covered by the sharper small-tau condition
run out_p22_failure.txt        python3 p22_failure.py rf2f.npz
rm -rf __pycache__
md5sum *.py *.npz replay.sh > MD5SUMS.txt
