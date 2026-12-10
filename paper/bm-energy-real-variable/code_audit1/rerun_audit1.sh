#!/bin/bash
# Paper auditor 1: rerun the six scripts of ../code from a fresh /tmp copy, one thread, low priority,
# and compare each output byte for byte with the stored outputs. Writes rerun_audit1.log next to this script.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
SRC="$HERE/../code"
W="$(mktemp -d /tmp/bm-audit1-rerun-XXXXXX)"
cp "$SRC"/*.py "$W"/
cd "$W" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
LOG="$HERE/rerun_audit1.log"
{
  echo "work directory: $W"
  python3 -c "import sys, numpy, scipy; print('python', sys.version.split()[0], '| numpy', numpy.__version__, '| scipy', scipy.__version__)"
  md5sum "$SRC"/*.py
} > "$LOG"
TIMEFORMAT="wall %Rs"
for s in check_energy_logspike check_lemmaN energy_logspike lemmaN_check shadow_check check_lemmaH_example; do
  t=$( { time timeout 900 nice -n 10 python3 "$s.py" > "out_$s.txt" 2>&1; echo "rc=$?" > "rc_$s"; } 2>&1 )
  res=""
  for ref in "$SRC/$s.txt" "$SRC/rerun_$s.txt"; do
    if [ -f "$ref" ]; then
      if cmp -s "out_$s.txt" "$ref"; then res="$res identical to $(basename "$ref");"; else res="$res DIFFERS from $(basename "$ref");"; fi
    fi
  done
  echo "$s.py: $(cat "rc_$s"); $t; md5 $(md5sum < "out_$s.txt" | cut -c1-32);$res" >> "$LOG"
  echo "--- output of $s.py:" >> "$LOG"
  cat "out_$s.txt" >> "$LOG"
done
echo "done" >> "$LOG"
