#!/usr/bin/env bash
# Paper audit 2 (version 4): rerun the nine fourth-pass scripts of code/ one at a time, single-threaded,
# each from a fresh copy in its own scratch directory, and compare with the stored outputs byte for byte.
# Usage: bash rerun_v4.sh /path/to/paper/busemann-petty-5/code /tmp/scratchdir
set -u
CODE="$1"; RUN="$2"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
mkdir -p "$RUN"
run_one () {  # name script stored_output mode(args...)  mode=self|print
  local name="$1" script="$2" stored="$3" mode="$4"; shift 4
  local d="$RUN/$name"; rm -rf "$d"; mkdir -p "$d"
  cp -p "$CODE/$script" "$d/"
  if [ "$script" = "test_lemma_L.py" ]; then cp -p "$CODE/test_r1_polygons.py" "$d/"; fi
  local out
  if [ "$mode" = self ]; then out="$d/$stored"; rm -f "$out"; else out="$d/printed.txt"; fi
  local t0=$(date +%s.%N)
  if [ "$mode" = self ]; then
    (cd "$d" && timeout 300 python3 -B "$script" "$@" > "$d/stdout.txt" 2> "$d/stderr.txt"); rc=$?
  else
    (cd "$d" && timeout 300 python3 -B "$script" "$@" > "$out" 2> "$d/stderr.txt"); rc=$?
  fi
  local t1=$(date +%s.%N)
  local same="DIFFERENT"; cmp -s "$out" "$CODE/$stored" && same="IDENTICAL"
  printf "%-28s rc=%s time=%6.1fs stderr_bytes=%s output=%s md5=%s\n" "$name" "$rc" "$(awk -v a="$t0" -v b="$t1" 'BEGIN{printf "%.1f", b-a}')" \
    "$(stat -c %s "$d/stderr.txt")" "$same" "$(md5sum < "$out" | cut -c1-32)"
}
run_one check_conventions   check_conventions.py   check_conventions.txt   print
run_one check_normalization check_normalization.py check_normalization.txt print
run_one check_D3_operators  check_D3_operators.py  check_D3_operators.txt  self
run_one check_legendre      check_legendre.py      check_legendre.txt      self
run_one test_lemma_L        test_lemma_L.py        test_lemma_L.txt        print
run_one test_D1             test_D1.py             test_D1.txt             print
run_one test_r1_polygons_11 test_r1_polygons.py    test_r1_polygons_seed11.txt print 4000 11
run_one test_r1_polygons_12 test_r1_polygons.py    test_r1_polygons_seed12.txt print 4000 12
run_one exact_D1            exact_D1.py            exact_D1.txt            self
echo DONE
