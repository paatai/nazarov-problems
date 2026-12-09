#!/usr/bin/env bash
# Compare fresh reruns of ../code/ (made in a scratch copy) with the stored outputs.
# Usage: bash compare_reruns.sh RERUN_DIR > rerun_comparison.txt
#   RERUN_DIR holds the rerun outputs (*.txt) and *.time files.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
CODE="$HERE/../code"
OUT="$1"
WORK="$(mktemp -d)"

echo "stored outputs: $CODE"
echo "rerun outputs:  $OUT"
echo
for f in arcs_n1e5.txt arcs_n1e4.txt b1_nonadaptive.txt checks.txt progressions.txt \
         pseudorandom_sublevel.txt small_m.txt random_min.txt; do
  if cmp -s "$CODE/$f" "$OUT/$f"; then echo "IDENTICAL            $f"
  else echo "DIFFERS              $f"; diff "$CODE/$f" "$OUT/$f" | head -20; fi
done
f=bohr2_adaptive.txt
if diff <(sed -E 's/time [0-9]+s/time Xs/' "$CODE/$f") <(sed -E 's/time [0-9]+s/time Xs/' "$OUT/$f") >/dev/null; then
  echo "IDENTICAL up to timing fields ('time Ns')  $f ($(diff "$CODE/$f" "$OUT/$f" | grep -c '^<') timing lines differ)"
else echo "DIFFERS              $f"; diff "$CODE/$f" "$OUT/$f" | head -20; fi

cp "$CODE"/*.py "$WORK"/
for f in "$OUT"/*.txt; do cp "$f" "$WORK"/; done
cd "$WORK"
python3 summary_v2.py > summary_v2.txt 2>&1
if cmp -s summary_v2.txt "$CODE/summary_v2.txt"; then echo "IDENTICAL            summary_v2.txt (summary_v2.py on the rerun outputs)"
else echo "DIFFERS              summary_v2.txt"; diff summary_v2.txt "$CODE/summary_v2.txt" | head -20; fi
python3 summarize.py > summary.txt 2>&1
if cmp -s summary.txt "$CODE/summary.txt"; then echo "IDENTICAL            summary.txt (summarize.py on the rerun random_min.txt)"
else echo "DIFFERS              summary.txt"; diff summary.txt "$CODE/summary.txt" | head -20; fi
echo
echo "run times (from the *.time files):"
for t in "$OUT"/*.time; do
  echo "  $(basename "$t"): $(grep -E '^real|total time' "$t" | tr '\n' ' ')"
done
rm -rf "$WORK"
