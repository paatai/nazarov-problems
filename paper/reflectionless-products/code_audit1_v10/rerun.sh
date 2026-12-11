#!/bin/bash
# Rerun stored twelfth-pass scripts of code/ in a fresh /tmp directory and compare with the stored outputs.
set -u
SRC=/workspace/paper/reflectionless-products/code
D=/tmp/refl_v10_audit1_rerun_$(date +%s)
mkdir -p "$D/code"
cp "$SRC/qmin.py" "$SRC/hm_test.py" "$SRC/hm_check2.py" "$SRC/hm_check4.py" "$D/code/"
cd "$D/code"
echo "rerun dir: $D/code"
md5sum qmin.py hm_test.py hm_check2.py hm_check4.py
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2
for s in "$@"; do
  t0=$(date +%s)
  nice -n 10 python3 "$s.py" > "$s.rerun.txt" 2> "$s.rerun.err"
  echo "$s exit $? ($(( $(date +%s) - t0 )) s wall)"
  echo "stderr lines: $(wc -l < "$s.rerun.err")"; head -3 "$s.rerun.err"
  if cmp -s "$s.rerun.txt" "$SRC/$s.txt"; then echo "$s: stdout byte-identical to stored $s.txt"; else echo "$s: DIFFERS from stored"; diff "$s.rerun.txt" "$SRC/$s.txt" | head -20; fi
  md5sum "$s.rerun.txt" "$SRC/$s.txt"
done
echo RERUN_DONE
