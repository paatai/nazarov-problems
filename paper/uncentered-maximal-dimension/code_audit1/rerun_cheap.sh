#!/usr/bin/env bash
# Paper audit 1: rerun the cheap scripts of ../code/ in a scratch copy (/tmp/audit1_run), single-threaded
# (pinned to one core, BLAS threads = 1) at nice -n 10, and compare their outputs with the stored ones.
# Log: rerun_cheap.txt (this directory).  The stored files in ../code/ are not touched.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
SRC="$HERE/../code"
RUN=/tmp/audit1_run
LOG="$HERE/rerun_cheap.txt"
rm -rf "$RUN"; mkdir -p "$RUN"; cp -p "$SRC"/* "$RUN"/
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
cd "$RUN"
: > "$LOG"
echo "rerun of ../code in $RUN, $(date -u), python $(python3 -c 'import sys,numpy,scipy;print(sys.version.split()[0],"numpy",numpy.__version__,"scipy",scipy.__version__)')" >> "$LOG"
run() {  # run <script> <stored stdout file or -> <timeout s>
  local s="$1" stored="$2" to="$3" out="$RUN/${1%.py}.audit1.out"
  local t0=$(date +%s)
  timeout "$to" taskset -c 0 nice -n 10 python3 "$s" > "$out" 2>&1
  local rc=$?
  local t1=$(date +%s)
  printf '\n=== %s  exit=%s  wall=%ss\n' "$s" "$rc" "$((t1 - t0))" >> "$LOG"
  if [ "$stored" != "-" ]; then
    if [ -f "$RUN/$stored" ] && [ "$stored" != "${s%.py}.audit1.out" ]; then
      # stored stdout file (copied from ../code) vs new stdout
      if diff -q <(sed 's/"sec": [0-9.]*/"sec": X/' "$SRC/$stored") <(sed 's/"sec": [0-9.]*/"sec": X/' "$out") > /dev/null; then
        echo "stdout identical to stored $stored (timings masked)" >> "$LOG"
      else
        echo "stdout differs from stored $stored (timings masked); diff:" >> "$LOG"
        diff <(sed 's/"sec": [0-9.]*/"sec": X/' "$SRC/$stored") <(sed 's/"sec": [0-9.]*/"sec": X/' "$out") | head -40 >> "$LOG"
      fi
    fi
  fi
  echo "--- new stdout (first 60 lines):" >> "$LOG"; head -60 "$out" >> "$LOG"
}
# script                      stored stdout                timeout
run verify_partitions.py       verify_partitions.txt        900
run check_constants.py         check_constants.txt          900
run const_checks.py            -                            900
run lambda_newton.py           -                            900
run cube_products.py           -                            900
run kls_check.py               kls_check.txt                900
run kls_check_refined.py       kls_check_refined.txt        900
run check_lens.py              -                            600
run ball_indicator_exact_t.py  ball_indicator_exact_t.txt   900
run milp_integral.py           -                            600
run fpl3d.py                   -                            600
run run_fpl.py                 -                            900
run trotter_test.py            trotter_test.txt             1500
# scripts that write their own .txt/.json in the cwd: compare with the stored copies
echo "" >> "$LOG"; echo "=== comparison of files written by the scripts with the stored copies in ../code" >> "$LOG"
for f in const_checks.txt milp_integral.txt fpl3d.txt run_fpl.txt verify_partitions.json check_constants.json \
         lambda_newton.json cube_products.json kls_check.json check_lens.json trotter_test.json; do
  if [ -f "$RUN/$f" ]; then
    if cmp -s "$SRC/$f" "$RUN/$f"; then echo "$f: byte-identical to stored" >> "$LOG";
    else
      python3 - "$SRC/$f" "$RUN/$f" >> "$LOG" 2>&1 <<'EOF'
import json, sys, re
a, b = sys.argv[1], sys.argv[2]
def nums(path):
    s = open(path).read()
    s = re.sub(r'"sec": [0-9.eE+-]+', '"sec": 0', s)
    s = re.sub(r'sec[= ]+[0-9.]+', 'sec=0', s)
    return [float(x) for x in re.findall(r'-?\d+\.?\d*(?:[eE][-+]?\d+)?', s)], s
na, sa = nums(a); nb, sb = nums(b)
name = a.split('/')[-1]
if sa == sb:
    print(f"{name}: identical after masking timings")
elif len(na) == len(nb):
    d = max((abs(x - y) / max(1e-300, abs(x)) for x, y in zip(na, nb)), default=0.0)
    print(f"{name}: differs (same number of numbers, max relative difference {d:.3g})")
else:
    print(f"{name}: differs ({len(na)} vs {len(nb)} numbers)")
EOF
    fi
  else echo "$f: not produced" >> "$LOG"; fi
done
echo "" >> "$LOG"; echo "done $(date -u)" >> "$LOG"
