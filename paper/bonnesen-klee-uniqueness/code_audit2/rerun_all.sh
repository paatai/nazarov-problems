#!/usr/bin/env bash
# Paper audit 2: rerun every script of code/ in a scratch copy and diff against the stored outputs.
# Usage: bash rerun_all.sh   (writes /tmp/audit2_rerun/... and rerun_summary.txt next to this script)
set -u
SRC=/workspace/paper/bonnesen-klee-uniqueness/code
DST=/tmp/audit2_rerun
HERE=$(cd "$(dirname "$0")" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
rm -rf "$DST" && cp -r "$SRC" "$DST"
run() {  # dir, outname, command...
  local d=$1 o=$2; shift 2
  ( cd "$DST/$d" && { time nice -n 10 "$@" ; } > "$o.rerun" 2>&1 )
}
T0=$(date +%s)
run code_A beta_majorana.txt python3 beta_majorana.py
run code_A bilinear_top.txt python3 bilinear_checks.py top
run code_A bilinear_kappa.txt python3 bilinear_checks.py kappa 3 5 7 9 11 13 15
run code_A bilinear_fixed.txt python3 bilinear_checks.py fixed 5 7 9 11 13 15 17 19 21 25
run code_A bilinear_pair.txt python3 bilinear_checks.py pair 13 15 17
run code_hostile_A beta_exact.txt python3 beta_exact.py
run code_hostile_A indep_B_checks.txt python3 indep_B_checks.py
run code_hostile_A zonal_ratio_scan.txt python3 zonal_ratio_scan.py
run code_hostile_A zonal_zero_divisor.txt python3 zonal_zero_divisor.py
run code_hostile_A zonal_zero_divisor2.txt python3 zonal_zero_divisor2.py
run code_blind_A check_R1_beta.txt python3 check_R1_beta.py
run code_blind_A check_B_bilinear.txt python3 check_B_bilinear.py
run code_blind_A check_R3_remainder.txt python3 check_R3_remainder.py
T1=$(date +%s)
{
  echo "rerun of code/ in $DST, total wall time $((T1-T0)) s"
  strip() { grep -vE '^(real|user|sys)[[:space:]]|^$|PAIR-DONE' "$1" | sed -E 's/[0-9.]+ ?s\]/Xs]/g; s/[0-9.]+ ?s\)/Xs)/g'; }
  for f in $(cd "$DST" && find . -name "*.txt.rerun" | sort); do
    base=${f%.rerun}
    nd=$(diff <(strip "$SRC/$base") <(strip "$DST/$f") | grep -c '^[<>]')
    echo "== $base: differing lines after masking timing tokens = $nd"
    diff <(strip "$SRC/$base") <(strip "$DST/$f") | head -20
  done
  for p in pair_L13.txt pair_L15.txt pair_L17.txt; do
    if cmp -s "$SRC/code_A/$p" "$DST/code_A/$p"; then echo "code_A/$p: byte-identical"; else echo "code_A/$p: DIFFERS"; fi
  done
} > "$HERE/rerun_summary.txt"
cat "$HERE/rerun_summary.txt"
