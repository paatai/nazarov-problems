#!/usr/bin/env bash
# Paper audit 1, confirmation round (revision 1): rerun the three new ball scripts of ../code/ in a scratch copy
# (BLAS threads 1, nice -n 10, one process each) and compare their outputs with the stored ones byte for byte.
HERE="$(cd "$(dirname "$0")" && pwd)"
RUN=/tmp/audit1_conf_run
rm -rf "$RUN"; mkdir -p "$RUN"; cp -p "$HERE"/../code/* "$RUN"/
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
cd "$RUN"
LOG="$HERE/conf_rerun_ball_gl.txt"
echo "rerun of ball_rates.py, ball_indicator_gl.py, ball_slab_gl.py in $RUN, $(date -u)" > "$LOG"
for s in ball_rates ball_indicator_gl ball_slab_gl; do
  ( t0=$(date +%s); timeout 1800 nice -n 10 python3 -u "$s.py" > "$RUN/$s.stdout" 2>&1; echo "$s exit=$? wall=$(( $(date +%s) - t0 ))s" > "$RUN/$s.status" ) &
done
wait
for s in ball_rates ball_indicator_gl ball_slab_gl; do
  cat "$RUN/$s.status" >> "$LOG"
  if cmp -s "$RUN/$s.txt" "$HERE/../code/$s.txt"; then echo "$s.txt: byte-identical to stored" >> "$LOG"
  else echo "$s.txt: differs from stored" >> "$LOG"; diff "$HERE/../code/$s.txt" "$RUN/$s.txt" >> "$LOG"; fi
  [ "$RUN/$s.txt" -nt "$RUN/$s.status" ] || [ "$(stat -c %Y "$RUN/$s.txt")" -gt "$(stat -c %Y "$HERE/../code/$s.txt")" ] && echo "$s.txt: rewritten by this run" >> "$LOG"
done
echo "CONF_FINISHED" >> "$LOG"
