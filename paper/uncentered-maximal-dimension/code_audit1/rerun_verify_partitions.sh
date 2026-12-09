#!/usr/bin/env bash
# Paper audit 1: rerun ../code/verify_partitions.py (the exact-arithmetic partition check) in a scratch copy:
# BLAS threads 1, nice -n 10, 900 s limit, unbuffered, no core pinning (pinning HiGHS to one core with taskset stalls
# its MILP far beyond its 60 s time limit).  Log: verify_partitions_rerun.txt.
HERE="$(cd "$(dirname "$0")" && pwd)"
RUN=/tmp/audit1_vp
rm -rf "$RUN"; mkdir -p "$RUN"; cp -p "$HERE"/../code/*.py "$RUN"/
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
cd "$RUN"
LOG="$HERE/verify_partitions_rerun.txt"
echo "rerun of verify_partitions.py in $RUN, $(date -u)" > "$LOG"
t0=$(date +%s)
timeout 900 nice -n 10 python3 -u verify_partitions.py >> "$LOG" 2>&1
echo "exit=$? wall=$(( $(date +%s) - t0 ))s" >> "$LOG"
if [ -f "$RUN/verify_partitions.json" ]; then
  python3 - "$HERE/../code/verify_partitions.json" "$RUN/verify_partitions.json" >> "$LOG" <<'PY'
import json, sys
a, b = (json.load(open(f)) for f in sys.argv[1:3])
strip = lambda d: [{k: v for k, v in r.items() if k != "sec"} for r in d["partitions"]]
print("enum_compare identical:", a["enum_compare"] == b["enum_compare"])
print("partition records identical to stored (timings ignored):", strip(a) == strip(b))
for r in b["partitions"]: print(r)
PY
fi
echo "VP_FINISHED" >> "$LOG"
