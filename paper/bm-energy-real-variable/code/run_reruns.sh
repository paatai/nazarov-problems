#!/bin/bash
# Rerun every script of this directory from a fresh copy in /tmp: one thread, low priority, 15 minutes per script.
# Outputs: rerun_<script>.txt and rerun_timings.txt, copied back next to the scripts.
set -u
SRC="$(cd "$(dirname "$0")" && pwd)"
W="$(mktemp -d /tmp/bm-energy-rerun-XXXXXX)"
cp "$SRC"/*.py "$W"/
cd "$W" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
{
  echo "work directory: $W"
  python3 -c "import sys, numpy, scipy; print('python', sys.version.split()[0], '| numpy', numpy.__version__, '| scipy', scipy.__version__)"
} > rerun_timings.txt
TIMEFORMAT="wall %Rs, user %Us, sys %Ss"
for s in check_energy_logspike check_lemmaN energy_logspike lemmaN_check shadow_check check_lemmaH_example; do
  { time timeout 900 nice -n 10 python3 "$s.py" > "rerun_$s.txt" 2>&1; echo "exit code $?" > "rc_$s"; } 2> "time_$s"
  echo "$s.py: $(cat "rc_$s"); $(cat "time_$s")" >> rerun_timings.txt
done
cp rerun_*.txt "$SRC"/
echo "done" >> "$SRC"/rerun_timings.txt
