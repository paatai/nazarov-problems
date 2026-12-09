#!/bin/bash
# Paper audit 1 (version 2): rerun every script of the three new code/ directories from copies in /tmp
# and compare each output byte for byte with the stored .txt. At most 2 threads, nice -n 10, timeout 600.
set -u
SRC=/workspace/paper/mps-inequality/code
RUN=/tmp/audit1v2_run
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 NUMEXPR_NUM_THREADS=2
rm -rf "$RUN"; mkdir -p "$RUN"
for d in protected_runs protected_runs_indep two_block_direct; do
  mkdir -p "$RUN/$d"; cp "$SRC/$d"/*.py "$RUN/$d/"
done
run_file() {  # scripts that write their own .txt in the cwd
  local d=$1 s=$2 t0=$SECONDS
  ( cd "$RUN/$d" && timeout 600 nice -n 10 python3 "$s" > /dev/null ); echo "$d/$s: exit $?, $((SECONDS-t0)) s"
}
run_stdout() {  # scripts whose output is stdout
  local d=$1 s=$2 t0=$SECONDS
  ( cd "$RUN/$d" && timeout 600 nice -n 10 python3 "$s" > "${s%.py}.txt" ); echo "$d/$s: exit $?, $((SECONDS-t0)) s"
}
run_stdout protected_runs constants.py
run_file protected_runs bounds_check.py
run_file protected_runs leak_growth.py
run_file protected_runs dual_check.py
run_stdout protected_runs_indep checks_elementary.py
run_stdout protected_runs_indep dual_indep.py
run_stdout protected_runs_indep dual_indep_C.py
run_stdout two_block_direct constants.py
echo "== comparison with stored outputs =="
for d in protected_runs protected_runs_indep two_block_direct; do
  for f in "$SRC/$d"/*.txt; do
    b=$(basename "$f")
    if cmp -s "$f" "$RUN/$d/$b"; then echo "IDENTICAL $d/$b"; else echo "DIFFERS   $d/$b"; fi
  done
done
