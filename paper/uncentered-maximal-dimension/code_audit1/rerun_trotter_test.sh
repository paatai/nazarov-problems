#!/usr/bin/env bash
# Paper audit 1: rerun ../code/trotter_test.py (scaled-down Trotter sets) in a scratch copy: BLAS threads 1,
# nice -n 10, no core pinning, 600 s limit (the stored run reports that (64,32) did not finish, so it is cut off here).
# The script writes trotter_test.json after each instance; the first six records are compared with the stored ones.
HERE="$(cd "$(dirname "$0")" && pwd)"
RUN=/tmp/audit1_tt
rm -rf "$RUN"; mkdir -p "$RUN"; cp -p "$HERE"/../code/*.py "$RUN"/
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
cd "$RUN"
LOG="$HERE/trotter_test_rerun.txt"
echo "rerun of trotter_test.py in $RUN, $(date -u)" > "$LOG"
t0=$(date +%s)
timeout 600 nice -n 10 python3 -u trotter_test.py >> "$LOG" 2>&1
echo "exit=$? wall=$(( $(date +%s) - t0 ))s" >> "$LOG"
python3 - "$HERE/../code/trotter_test.json" "$RUN/trotter_test.json" >> "$LOG" <<'PY'
import json, sys
a, b = (json.load(open(f)) for f in sys.argv[1:3])
a = a if isinstance(a, list) else a.get("runs", a)
b = b if isinstance(b, list) else b.get("runs", b)
for x, y in zip(a, b):
    same = all(x.get(k) == y.get(k) for k in ("vol", "n_cubes", "partition", "name"))
    print(f"{y['name']}: vol/cubes/partition identical: {same}; excess stored {x['excess']:.2e}, rerun {y['excess']:.2e}")
print(f"stored records: {len(a)}, rerun records: {len(b)}")
PY
echo "TT_FINISHED" >> "$LOG"
