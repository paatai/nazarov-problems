#!/usr/bin/env bash
# one process per case, single core (CPU 4), BLAS threads 1, nice -n 10; 600 s wall limit per case;
# then the disc case (case 0) again without core pinning, since HiGHS stalls on it when pinned with taskset
HERE="$(cd "$(dirname "$0")" && pwd)"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
LOG="$HERE/verify_partitions_percase.txt"
echo "per-case rerun of the 7 exact partition checks, $(date -u)" > "$LOG"
for i in 1 2 3 4 5 6 0; do
  t0=$(date +%s)
  out=$(timeout 600 taskset -c 4 nice -n 10 python3 -u "$HERE/verify_partitions_percase.py" "$i" 2>&1 | tail -3)
  rc=$?
  echo "case $i: $out  [wall $(( $(date +%s) - t0 ))s]" >> "$LOG"
done
echo "PERCASE_FINISHED" >> "$LOG"
echo "--- disc case without core pinning (nice -n 10, BLAS threads 1), $(date -u)" >> "$LOG"
t0=$(date +%s)
timeout 600 nice -n 10 python3 -u "$HERE/verify_partitions_percase.py" 0 2>&1 | tail -3 >> "$LOG"
echo "[wall $(( $(date +%s) - t0 ))s]" >> "$LOG"
