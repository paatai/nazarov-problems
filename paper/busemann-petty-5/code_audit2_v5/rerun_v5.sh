#!/usr/bin/env bash
# Audit 2, version 5: rerun the five new stored outputs of code/ sequentially (one thread),
# each from a fresh copy in its own directory, and compare with the stored output.
# For r4_checks_seed*.txt the stored files end with the shell's `time` lines (blank, real, user, sys);
# the comparison drops those four lines from the stored copy.
set -u
SRC=/workspace/paper/busemann-petty-5/code
RUN=${1:-/tmp/bp5v5_audit2_run}
rm -rf "$RUN"; mkdir -p "$RUN"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
run_one () {  # name script stored [args...]
  local name=$1 script=$2 stored=$3; shift 3
  local d="$RUN/$name"; mkdir -p "$d"; cp -p "$SRC/$script" "$d/"
  local t0=$(date +%s.%N)
  ( cd "$d" && timeout 300 python3 -B "$script" "$@" > out.txt 2> err.txt ); local rc=$?
  local t1=$(date +%s.%N)
  local stored_cmp="$d/stored_cmp.txt"
  case "$stored" in
    r4_checks_seed*) head -n -4 "$SRC/$stored" > "$stored_cmp" ;;
    *) cp "$SRC/$stored" "$stored_cmp" ;;
  esac
  if cmp -s "$d/out.txt" "$stored_cmp"; then same=IDENTICAL; else same=DIFFERENT; fi
  printf '%-22s rc=%s wall=%6.1fs stderr_bytes=%s new_files=%s %s\n' "$name" "$rc" \
    "$(awk -v a="$t0" -v b="$t1" 'BEGIN { print b - a }')" "$(stat -c %s "$d/err.txt")" \
    "$(ls "$d" | grep -v -e out.txt -e err.txt -e stored_cmp.txt -e "$script" | wc -l)" "$same"
}
run_one ell_e_examples ell_e_examples.py ell_e_examples.txt
run_one check_E check_E.py check_E.txt
run_one polygons_G1_mon_L polygons_G1_mon_L.py polygons_G1_mon_L.txt
run_one r4_checks_5 r4_checks.py r4_checks_seed5.txt 5
run_one r4_checks_6 r4_checks.py r4_checks_seed6.txt 6
echo DONE
