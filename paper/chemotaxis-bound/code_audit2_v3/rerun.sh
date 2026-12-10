#!/bin/bash
# Audit 2 (v3): rerun the scripts behind the printed numbers of Sections 7.2, 8 and 11.2 in a fresh copy under /tmp,
# one thread, 300 s limit per run, and compare with the stored outputs. Skipped (over 5 min):
# radial_kernel/lemmaF_check.py with METHOD=dehoog for gamma = 1e4 (README: about 6 min).
set -u
SRC=/workspace/paper/chemotaxis-bound/code
W=$(mktemp -d /tmp/audit2v3_rerun.XXXX)
cp -r "$SRC"/. "$W"/
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
echo "workdir $W"
run() {  # dir, outname, command...
  local d=$1 out=$2; shift 2
  cd "$W/$d" || return
  local t0=$EPOCHREALTIME
  timeout 300 bash -c "$*" > "$out.rerun" 2> "$out.stderr"
  local rc=$?
  local t1=$EPOCHREALTIME
  printf '%-22s %-28s rc=%s time=%.1fs ' "$d" "$out" "$rc" "$(awk -v a="$t0" -v b="$t1" 'BEGIN{print b-a}')"
  if cmp -s "$out.rerun" "$SRC/$d/$out"; then echo "IDENTICAL"; else echo "DIFFERS"; diff "$SRC/$d/$out" "$out.rerun" | head -8; fi
  [ -s "$out.stderr" ] && { echo "  stderr:"; head -3 "$out.stderr"; }
}
run radial_bound iii_constants_out.txt "python3 iii_constants.py"
run radial_bound check_F2b_out.txt "python3 check_F2b.py"
run radial_bound check_Fprime_out.txt "PYTHONPATH=../radial_kernel python3 check_Fprime.py"
run radial_bound_indep hc_constants_out.txt "python3 hc_constants.py"
run radial_bound_indep hc_return_large_a_out.txt "(python3 hc_return_large_a.py; echo LARGEDONE)"
run radial_bound_indep hc_return_larger_a_out.txt "python3 hc_return_larger_a.py"
run radial_kernel besq_density_sup_out.txt "python3 besq_density_sup.py"
run radial_kernel rim_kernel_output.txt "python3 rim_kernel.py"
run radial_kernel_indep kernel_check_out.txt "python3 kernel_check.py"
run radial_kernel lemmaF_out.txt "(python3 lemmaF_check.py 100 30 0.005 0.01 0.02 0.05 0.2 1.0; python3 lemmaF_check.py 1000 30 0.0005 0.001 0.002 0.005 0.05 1.0; echo DONE)"
run radial_bound_indep hc_return_part_out.txt "(python3 hc_return_part.py; echo RETDONE)"
echo ALLDONE
