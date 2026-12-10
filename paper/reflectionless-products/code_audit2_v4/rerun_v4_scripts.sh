#!/usr/bin/env bash
# Rerun the six version-4 scripts of code/ from a fresh /tmp copy, one thread, 15-minute timeout per run,
# and compare stdout with the stored outputs. Writes only into a fresh /tmp directory.
set -u
SRC=/workspace/paper/reflectionless-products/code
W=$(mktemp -d /tmp/audit2v4_code_XXXXXX)
cp "$SRC"/check_kernel_tail.py "$SRC"/r_star_scan.py "$SRC"/atoms_halfline.py "$SRC"/interval_atom.py \
   "$SRC"/indep_rstar.py "$SRC"/indep_phi_poisson.py "$W"/
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
cd "$W"
echo "workdir $W"
run() {  # name stored_output cmd...
  local name=$1 stored=$2; shift 2
  local t0=$(date +%s.%N)
  timeout 900 "$@" > "$name.out" 2> "$name.err"
  local rc=$?
  local t1=$(date +%s.%N)
  local dt=$(python3 -c "print(f'{$t1-$t0:.1f}')")
  if cmp -s "$name.out" "$SRC/$stored"; then same=IDENTICAL; else same=DIFFERS; fi
  echo "$name rc=$rc time=${dt}s stdout_vs_stored=$same md5=$(md5sum < "$name.out" | cut -c1-32) stderr_bytes=$(wc -c < "$name.err")"
}
run check_kernel_tail check_kernel_tail_output.txt python3 check_kernel_tail.py
run r_star_scan r_star_scan_output.txt python3 r_star_scan.py
run atoms_halfline_b03 atoms_halfline_b03_output.txt python3 atoms_halfline.py 0.3
run atoms_halfline_b05 atoms_halfline_b05_output.txt python3 atoms_halfline.py 0.5
run atoms_halfline_b08 atoms_halfline_b08_output.txt python3 atoms_halfline.py 0.8
run indep_rstar indep_rstar_output.txt python3 indep_rstar.py
run indep_phi_poisson indep_phi_poisson_output.txt python3 indep_phi_poisson.py
run interval_atom_conv_b05 interval_atom_conv_b05_output.txt python3 interval_atom.py 0.5 conv
run interval_atom_curve_b03 interval_atom_curve_b03_output.txt python3 interval_atom.py 0.3 curve
run interval_atom_curve_b05 interval_atom_curve_b05_output.txt python3 interval_atom.py 0.5 curve
run interval_atom_curve_b08 interval_atom_curve_b08_output.txt python3 interval_atom.py 0.8 curve
echo "stderr of interval_atom runs:"; head -3 interval_atom_conv_b05.err
