#!/usr/bin/env bash
# Audit 2, version 3: rerun the six third-pass scripts of code/ from a fresh copy,
# one thread, low priority, no bytecode, at most 300 s each; compare with the stored outputs.
set -u
SRC=/workspace/paper/uncentered-maximal-dimension/code
WORK=/tmp/a2v3_rerun
OUT=/workspace/paper/uncentered-maximal-dimension/code_audit2_v3
rm -rf "$WORK" && mkdir -p "$WORK"
for f in constants_and_ray_lemma.py rho_rays.py cover_2d.py consistency.py rho_indep.py run_rho.py whitney_check.py; do
  cp "$SRC/$f" "$WORK/"
done
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$WORK"
SUMMARY="$OUT/a2v3_rerun_summary.txt"
: > "$SUMMARY"
python3 --version >> "$SUMMARY" 2>&1
python3 -c "import numpy, scipy, mpmath; print('numpy', numpy.__version__, 'scipy', scipy.__version__, 'mpmath', mpmath.__version__)" >> "$SUMMARY" 2>&1
for s in constants_and_ray_lemma consistency cover_2d whitney_check rho_rays run_rho; do
  t0=$(date +%s.%N)
  timeout 300 nice -n 10 python3 -B "$s.py" > "$WORK/$s.out" 2> "$WORK/$s.err"
  rc=$?
  t1=$(date +%s.%N)
  wall=$(python3 -c "print(f'{$t1-$t0:.1f}')")
  if cmp -s "$WORK/$s.out" "$SRC/$s.txt"; then same="identical"; else same="DIFFERS"; fi
  echo "$s: exit $rc, wall ${wall} s, stderr $(wc -c < "$WORK/$s.err") bytes, stdout md5 $(md5sum < "$WORK/$s.out" | cut -c1-32), vs stored: $same" >> "$SUMMARY"
  cp "$WORK/$s.out" "$OUT/a2v3_rerun_$s.txt"
done
find "$WORK" -name '__pycache__' -o -name '*.pyc' >> "$SUMMARY"
echo done >> "$SUMMARY"
