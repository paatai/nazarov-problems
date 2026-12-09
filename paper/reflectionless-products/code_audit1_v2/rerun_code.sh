#!/usr/bin/env bash
# Rerun every script of ../code/ on a copy in /tmp (two at a time, nice 10, timeout 600 s each)
# and compare each stdout with the stored *_output.txt (text files only).
set -u
SRC="$(cd "$(dirname "$0")/../code" && pwd)"
RUN="${1:-/tmp/rp_v2_audit1_run}"
rm -rf "$RUN" && mkdir -p "$RUN" && cp "$SRC"/*.py "$RUN"/ && cd "$RUN"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1

run_one() {
  s="$1"; args=""
  [ "$s" = check_atom_and_density_pairing ] && args="16"
  start=$(date +%s%N)
  nice -n 10 timeout 600 python3 "$s.py" $args > "${s}_output.txt" 2> "${s}_stderr.txt"
  rc=$?
  end=$(date +%s%N)
  ms=$(( (end - start) / 1000000 ))
  printf '%s rc=%s %d.%01ds stderr_bytes=%s\n' "$s" "$rc" $((ms / 1000)) $(((ms % 1000) / 100)) \
    "$(wc -c < "${s}_stderr.txt")" >> times.txt
}
export -f run_one

ls "$SRC"/*.py | xargs -n1 basename | sed 's/\.py$//' | xargs -P 2 -I{} bash -c 'run_one {}'

echo "=== comparison with stored outputs"
for f in "$SRC"/*_output.txt; do
  b=$(basename "$f")
  if cmp -s "$f" "$RUN/$b"; then echo "IDENTICAL  $b"; else echo "DIFFERENT  $b"; diff "$f" "$RUN/$b" | head -20; fi
done
echo "=== times"; sort times.txt
