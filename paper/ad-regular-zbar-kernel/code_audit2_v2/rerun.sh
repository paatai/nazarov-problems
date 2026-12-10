#!/usr/bin/env bash
# Paper audit 2 (version 2), N053: rerun of the scripts in ../code, single-threaded, nice -n 10,
# in copies under rerun/ (the scripts write their .txt next to themselves).
set -u
cd "$(dirname "$0")"
mkdir -p rerun
cp ../code/*.py rerun/
cd rerun
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
: > rerun_log.txt
for s in touching_T4 touching_T4R crosscheck_T4 multipole_check compare_bounds indep_cm; do
  t0=$(date +%s); echo "== $s start $(date +%H:%M:%S)" >> rerun_log.txt
  nice -n 10 python3 "$s.py" > "$s.stdout" 2> "$s.stderr"; rc=$?
  echo "== $s exit $rc $(date +%H:%M:%S) ($(( $(date +%s) - t0 )) s)" >> rerun_log.txt
done
for arg in "H7 5" "T3 8" "Sq4 7"; do
  set -- $arg
  t0=$(date +%s); echo "== twisted_scan $1 L=$2 start $(date +%H:%M:%S)" >> rerun_log.txt
  nice -n 10 python3 twisted_scan.py "$1" "$2" > "twisted_scan_$1.stdout" 2> "twisted_scan_$1.stderr"; rc=$?
  echo "== twisted_scan $1 exit $rc $(date +%H:%M:%S) ($(( $(date +%s) - t0 )) s)" >> rerun_log.txt
done
echo ALLDONE >> rerun_log.txt
cd .. && python3 compare_reruns.py
