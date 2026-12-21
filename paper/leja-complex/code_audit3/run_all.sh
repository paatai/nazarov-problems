#!/usr/bin/env bash
# Independent checks of paper audit 3 (paper/leja-complex, Section 8). Single-threaded, low priority.
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for s in check_b65 check_binary check_stacks check_lemma84 check_golden required_changes; do
  nice -n 10 python3 "$s.py" > "$s.out" 2>&1
  tail -n 1 "$s.out"
done
