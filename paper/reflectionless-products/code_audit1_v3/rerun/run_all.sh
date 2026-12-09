#!/usr/bin/env bash
# Rerun of the third-pass scripts of code/ on copies in this directory (auditor 1, version 3).
# Single-threaded, nice -n 10.  Scripts that write their own <name>_output.txt do so here;
# for the print-only scripts, stdout and stderr go to <name>_output.txt as in code/.
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
run_file() {  # script writes <name>_output.txt itself
  local s=$1; local t0=$(date +%s)
  nice -n 10 python3 "$s" > "${s%.py}_stdout.txt" 2>&1; local rc=$?
  echo "$s rc=$rc seconds=$(( $(date +%s) - t0 ))" >> timings.txt
}
run_print() {  # script prints; capture stdout and stderr
  local s=$1; local t0=$(date +%s)
  nice -n 10 python3 "$s" > "${s%.py}_output.txt" 2>&1; local rc=$?
  echo "$s rc=$rc seconds=$(( $(date +%s) - t0 ))" >> timings.txt
}
: > timings.txt
for s in "$@"; do
  case "$s" in
    check_spheres_exponents.py|check_spheres_poisson.py|check_halfline_poisson.py) run_file "$s" ;;
    *) run_print "$s" ;;
  esac
done
echo DONE >> timings.txt
