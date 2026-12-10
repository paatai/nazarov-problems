#!/bin/bash
# Rerun the seven new version-3 scripts of code/ from fresh copies in /tmp, one thread each,
# two queues in parallel (at most 2 cores), then compare outputs byte for byte with the stored ones.
set -u
SRC=/workspace/paper/busemann-petty-5/code
BASE=/tmp/bp5v3-audit1-run
rm -rf "$BASE"; mkdir -p "$BASE"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1

run_one () {
  name=$1
  d="$BASE/$name"; mkdir -p "$d"
  cp -p "$SRC/$name.py" "$d/"
  cd "$d"
  t0=$(date +%s.%N)
  timeout 1800 python3 -B "$name.py" > stdout.log 2> stderr.log
  rc=$?
  t1=$(date +%s.%N)
  wall=$(python3 -c "print(round($t1-$t0,1))")
  if cmp -s "$d/$name.txt" "$SRC/$name.txt"; then same=IDENTICAL; else same=DIFFERENT; fi
  errsz=$(wc -c < stderr.log)
  echo "$name rc=$rc wall=${wall}s stderr_bytes=$errsz output=$same md5=$(md5sum < "$d/$name.txt" | cut -c1-32)" >> "$BASE/summary.txt"
}

( for n in test_endtoend abel_half_step exact_disc; do run_one $n; done ) &
( for n in exact_rolle test_signchanges test_rolle exact_crossing; do run_one $n; done ) &
wait
echo DONE >> "$BASE/summary.txt"
