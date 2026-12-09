#!/bin/bash
# Reruns the twelve certificates of Theorem D (Tables 2-3 of the paper) in two lanes (at most 2 cores), at nice 10,
# each run wrapped in `timeout 900`.  Logs: logs/<coefficient file>_rigorous_N<N>.txt; wall times: logs/run_times.txt.
# Parameters (N, s, t, precision) are those of the original runs, recorded in Tables 2-3 of the paper.
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
run() {  # file N s t prec
  local f=$1 N=$2 s=$3 t=$4 p=$5
  local log="logs/${f%.txt}_rigorous_N${N}.txt"
  local t0=$(date +%s.%N)
  timeout 900 nice -n 10 python3 rigorous_defect.py "data/$f" "$N" "$s" "$t" "$p" "$log" > /dev/null 2> "logs/${f%.txt}.err"
  local rc=$?
  local t1=$(date +%s.%N)
  printf "%-32s N=%-5s s=%-5s t=%-5s prec=%-4s exit=%d wall=%ss\n" "$f" "$N" "$s" "$t" "$p" "$rc" \
    "$(awk -v a="$t0" -v b="$t1" 'BEGIN{printf "%.1f", b-a}')" >> logs/run_times.txt
  [ -s "logs/${f%.txt}.err" ] || rm -f "logs/${f%.txt}.err"
}
rm -f logs/run_times.txt
(
  run hp_gn_coeffs_d0.35_M256.txt 3000 0.02 0.15 512
  run hp_gn_coeffs_d0.08_M256.txt  600 0.2  0.25 512
  run hp_gn_coeffs_d0.08_M128.txt  480 0.15 0.25 320
  run hp_gn_coeffs_d0.12_M128.txt  480 0.15 0.25 320
  run hp_gn_coeffs_d0.2_M128.txt   380 0.15 0.25 320
) &
(
  run hp_gn_coeffs_d0.3_M256.txt  1800 0.04 0.15 512
  run hp_gn_coeffs_d0.12_M256.txt  600 0.18 0.25 512
  run hp_gn_coeffs_d0.2_M256.txt   700 0.15 0.25 512
  run hp_gn_coeffs_d0.25_M256.txt  700 0.12 0.25 512
  run hp_gn_coeffs_d0.25_M128.txt  440 0.1  0.25 320
  run hp_gn_coeffs_d0.3_M128.txt  1100 0.04 0.15 320
  run hp_gn_coeffs_d0.35_M128.txt 1900 0.02 0.15 320
) &
wait
grep -H "^RESULT" logs/*_rigorous_N*.txt
