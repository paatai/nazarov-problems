#!/bin/bash
# Paper audit 1 (version 2): rerun every script of ../code from fresh copies outside the repository.
# Usage: bash rerun_v2.sh A|B|V1 [scratch_root]   (default /tmp/pbfp_aud1v2)
# Each queue uses its own copy of ../code (no shared files between queues), one thread, nice 10, timeout 900 s.
set -u
Q=$1
ROOT=${2:-/tmp/pbfp_aud1v2}
HERE=$(cd "$(dirname "$0")" && pwd)
ORIG="$HERE/../code"
W=$ROOT/run$Q/code
LOG=$ROOT/log_$Q.txt
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
rm -rf "$ROOT/run$Q" && mkdir -p "$W" && cp -p "$ORIG"/* "$W"/ && cd "$W" || exit 1
: > "$LOG"
run() {  # run <stdout-file> <cmd...>
  local out=$1; shift
  local t0 t1 rc
  t0=$(date +%s.%N)
  timeout 900 nice -n 10 "$@" > "$out" 2>&1
  rc=$?
  t1=$(date +%s.%N)
  awk -v c="$*" -v rc=$rc -v a=$t0 -v b=$t1 'BEGIN{printf "%-72s rc=%d  %7.1f s\n", c, rc, b-a}' >> "$LOG"
}
S=$ROOT/stdout_$Q
mkdir -p "$S"
if [ "$Q" = A ]; then
  run $S/scalar_eq.out python3 scalar_eq.py
  run $S/lemma_m_algebra.out python3 lemma_m_algebra.py
  run $S/saddle_check.out python3 saddle_check.py
  run $S/saddle_exact.out python3 saddle_exact.py
  run $S/newton_search.out python3 newton_search.py 40 200
  run $S/signed_solution.out python3 signed_solution.py
  run $S/second_signed.out python3 second_signed.py
  run $S/jets_check.out python3 jets_check.py
  run $S/positive_search.out python3 positive_search.py 40 400
  run $S/jensen_pair_check.out python3 jensen_pair_check.py
  run $S/jensen_pair_bump.out python3 jensen_pair_bump.py
  run $S/lemma_m_check_40000.out env NTH=40000 python3 lemma_m_check.py
  cp lemma_m_check.json $S/lemma_m_check_NTH40000.json
  run $S/lemma_m_check_160000.out env NTH=160000 python3 lemma_m_check.py
  cp lemma_m_check.json $S/lemma_m_check_NTH160000.json
  run $S/lemma_m_check_640000.out env NTH=640000 python3 lemma_m_check.py
  run $S/scalar_eq_independent.out python3 scalar_eq_independent.py
  run $S/signed_solutions_independent.out python3 signed_solutions_independent.py
  run $S/positive_search_independent.out python3 positive_search_independent.py
  run $S/bernstein_rho.out python3 bernstein_rho.py
  run $S/lemma_m_independent.out python3 lemma_m_independent.py
  run $S/writer_checks_v2.out python3 writer_checks_v2.py
  # the optimizer of jensen_pair.py rewrites jensen_pair.json, which jensen_pair_check.py reads; run it last, in a sub-copy
  mkdir -p jp && cp -p jensen_pair.py jp/ && (cd jp && run $S/jensen_pair.out python3 jensen_pair.py)
elif [ "$Q" = B ]; then
  run r1_checks.txt python3 r1_checks.py
  run r2_r6_checks.txt python3 r2_r6_checks.py
  run r4_spectrum.txt python3 r4_spectrum.py
  run $S/r8_search_N32_seed0.out python3 r8_search.py 32 60 0
  run r8_refine_N32_seed0.txt python3 r8_refine.py r8_search_N32_seed0.npz
  run r8_search_N48_seed1.txt python3 r8_search.py 48 3000 1
  run r8_search_N64_seed2.txt python3 r8_search.py 64 2000 2
  run $S/r8_search_osc_N64_seed21_start45.out python3 r8_search_osc.py 64 46 21 45
  run r8_search_osc_N96_seed22.txt python3 r8_search_osc.py 96 159 22 158
  run r8_refine_osc_N96_seed22.txt python3 r8_refine.py r8_search_osc_N96_seed22.npz 128 160 192 256 320
  run r8_check_trap.txt python3 r8_check_trap.py
  run r8_positive_lm_N32_seed12_d0.txt python3 r8_positive_lm.py 32 3000 12 0
  run r8_positive_lm_N48_seed14_d0.txt python3 r8_positive_lm.py 48 3000 14 0
  run r8_positive_lm_N32_seed11_d1.txt python3 r8_positive_lm.py 32 3000 11 1
  run r8_positive_lm_N48_seed13_d1.txt python3 r8_positive_lm.py 48 3000 13 1
  : > r8_highprec.txt
  for k in 2 3 1; do
    echo "##### solution #$k (file r8_search_N32_seed0_sol${k}_N256.npy)" >> r8_highprec.txt
    t0=$(date +%s)
    timeout 900 nice -n 10 python3 r8_highprec.py r8_search_N32_seed0_sol${k}_N256.npy 64 96 128 160 >> r8_highprec.txt 2>&1
    echo "r8_highprec.py sol$k rc=$? $(( $(date +%s) - t0 )) s" >> "$LOG"
  done
  run r8_hp_features.txt python3 r8_hp_features.py 128
  run r8_hp_jets.txt python3 r8_hp_jets.py
elif [ "$Q" = V1 ]; then
  for s in test_rev zonotope_checks zonotope_audit adjoint_L blind_zonotope_checks revolution_R4_check R7_two_step \
           cyl_linear cyl_linear_rerun rev_newton rev_iterate writer_checks R7_operator R7_two_step_long; do
    run $S/$s.out python3 $s.py
  done
fi
echo "QUEUE $Q DONE $(date -u)" >> "$LOG"
