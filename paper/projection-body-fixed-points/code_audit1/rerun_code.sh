#!/bin/bash
# Auditor 1: rerun every script of ../code in a scratch copy, single-threaded, nice 10.
# Usage: bash rerun_code.sh [scratch_dir]   (default /tmp/pbfp-audit1-run)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
HERE=$(cd "$(dirname "$0")" && pwd)
ORIG="$HERE/../code"
RUN=${1:-/tmp/pbfp-audit1-run}
mkdir -p "$RUN" && cp "$ORIG"/*.py "$RUN"/ && cd "$RUN" || exit 1
: > timings.txt
for s in test_rev zonotope_checks zonotope_audit adjoint_L blind_zonotope_checks revolution_R4_check R7_two_step \
         cyl_linear cyl_linear_rerun rev_newton rev_iterate writer_checks R7_operator R7_two_step_long; do
  t0=$(date +%s.%N)
  nice -n 10 python3 -B $s.py > $s.stdout 2> $s.stderr
  rc=$?
  t1=$(date +%s.%N)
  awk -v s=$s -v rc=$rc -v a=$t0 -v b=$t1 'BEGIN{printf "%-22s rc=%d  %.1f s\n", s, rc, b-a}' >> timings.txt
done
echo DONE >> timings.txt
