#!/usr/bin/env bash
# Paper audit 1 (version 4): rerun the six new scripts of code/ from a fresh /tmp copy,
# one thread, 15-minute timeout per run, and compare stdout with the stored outputs.
set -u
SRC=/workspace/paper/reflectionless-products/code
WORK=$(mktemp -d /tmp/audit1_v4_rerun_XXXXXX)
cp -p "$SRC"/*.py "$SRC"/*_output.txt "$WORK"/
cd "$WORK" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
echo "workdir: $WORK"
python3 -c "import sys, numpy, scipy, mpmath; print('python', sys.version.split()[0], 'numpy', numpy.__version__, 'scipy', scipy.__version__, 'mpmath', mpmath.__version__)"

run() {
  local out="$1"; shift
  local t0 t1 rc
  t0=$(date +%s.%N)
  taskset -c 0 timeout 900 "$@" > "rerun_$out" 2> "rerun_${out%.txt}.stderr"
  rc=$?
  t1=$(date +%s.%N)
  if cmp -s "rerun_$out" "$out"; then same=IDENTICAL; else same=DIFFERENT; fi
  printf '%-40s rc=%s  %6.1f s  %s  stored_md5=%s  rerun_md5=%s\n' "$out" "$rc" "$(awk -v a="$t0" -v b="$t1" 'BEGIN{print b-a}')" "$same" \
    "$(md5sum < "$out" | cut -c1-32)" "$(md5sum < "rerun_$out" | cut -c1-32)"
  if [ -s "rerun_${out%.txt}.stderr" ]; then echo "    stderr: $(head -c 300 "rerun_${out%.txt}.stderr" | tr '\n' ' ')"; fi
}

run check_kernel_tail_output.txt        python3 check_kernel_tail.py
run r_star_scan_output.txt              python3 r_star_scan.py
run atoms_halfline_b03_output.txt       python3 atoms_halfline.py 0.3
run atoms_halfline_b05_output.txt       python3 atoms_halfline.py 0.5
run atoms_halfline_b08_output.txt       python3 atoms_halfline.py 0.8
run indep_phi_poisson_output.txt        python3 indep_phi_poisson.py
run indep_rstar_output.txt              python3 indep_rstar.py
run interval_atom_conv_b05_output.txt   python3 interval_atom.py 0.5 conv
run interval_atom_curve_b03_output.txt  python3 interval_atom.py 0.3 curve
run interval_atom_curve_b05_output.txt  python3 interval_atom.py 0.5 curve
run interval_atom_curve_b08_output.txt  python3 interval_atom.py 0.8 curve
echo "DONE"
