#!/bin/bash
# Auditor 2: rerun the six scripts of ../code from a fresh /tmp copy, one thread, one core; compare with stored outputs.
# Writes nothing into ../code. Summary goes to a2_rerun_summary.txt next to this script.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
SRC="$HERE/../code"
W="$(mktemp -d /tmp/bm-energy-audit2-XXXXXX)"
cp "$SRC"/*.py "$W"/
cd "$W" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
OUT="$HERE/a2_rerun_summary.txt"
{
  echo "work directory: $W"
  python3 -c "import sys, numpy, scipy; print('python', sys.version.split()[0], '| numpy', numpy.__version__, '| scipy', scipy.__version__)"
} > "$OUT"
TIMEFORMAT="wall %Rs"
for s in check_energy_logspike check_lemmaN energy_logspike lemmaN_check shadow_check check_lemmaH_example; do
  { time taskset -c 0 timeout 900 python3 "$s.py" > "a2_$s.txt" 2>&1; echo "exit $?" > "rc_$s"; } 2> "time_$s"
  m=$(md5sum < "a2_$s.txt" | cut -c1-32)
  cmp_stored="(no stored original)"; cmp_rerun=""
  if [ -f "$SRC/$s.txt" ]; then
    if cmp -s "a2_$s.txt" "$SRC/$s.txt"; then cmp_stored="IDENTICAL to stored $s.txt"; else cmp_stored="DIFFERS from stored $s.txt"; fi
  fi
  if cmp -s "a2_$s.txt" "$SRC/rerun_$s.txt"; then cmp_rerun="IDENTICAL to rerun_$s.txt"; else cmp_rerun="DIFFERS from rerun_$s.txt"; fi
  echo "$s.py: $(cat "rc_$s"); $(cat "time_$s"); md5 $m; $cmp_stored; $cmp_rerun" >> "$OUT"
done
echo "done" >> "$OUT"
