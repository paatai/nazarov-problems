#!/bin/bash
# Audit 1 (v8): rerun the version-8 numerics from a fresh copy in /tmp, one thread, and compare with the stored outputs.
set -u
SRC=/workspace/paper/chemotaxis-bound/code
DST=/tmp/audit1_v8_repro_$(date +%Y%m%d_%H%M%S)
mkdir -p "$DST"
cp -r "$SRC/gap_regime" "$SRC/gap_regime_indep" "$SRC/gap_regime_blind" "$DST/"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
echo "rerun directory: $DST"
run() { # dir, outfile, command...
  local d=$1 o=$2; shift 2
  cd "$DST/$d" || exit 1
  local t0=$(date +%s.%N)
  bash -c "$*" > "$o.rerun" 2> "$o.rerun.err"
  local t1=$(date +%s.%N)
  if cmp -s "$o" "$o.rerun"; then st=IDENTICAL; else st=DIFFERS; fi
  printf "%-22s %-20s %8.1f s  %s\n" "$d" "$o" "$(awk -v a="$t0" -v b="$t1" 'BEGIN{print b-a}')" "$st"
  [ "$st" = DIFFERS ] && diff "$o" "$o.rerun" | sed 's/^/    /'
}
run gap_regime        out_C.txt          "python3 check_T.py C; echo DONE_C"
run gap_regime        out_D.txt          "python3 check_T.py D"
run gap_regime_blind  coupled_pde.out    "python3 coupled_pde.py"
run gap_regime_blind  static_R5.out      "python3 static_R5.py"
run gap_regime_indep  out_coupled_a.txt  "python3 coupled_check.py a"
run gap_regime_indep  out_coupled_b.txt  "python3 coupled_check.py b"
run gap_regime_indep  out_mc_dt.txt      "python3 mc_dt_check.py"
run gap_regime_indep  out_mc_01.txt      "python3 mc_identities.py 01"
run gap_regime_indep  out_mc_23.txt      "python3 mc_identities.py 23"
echo ALLDONE
# First run (Dec 10-11 2026, 8 cores, Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1): all outputs IDENTICAL except
# coupled_pde.out, whose only difference is the wall-clock stamp "run 2.6s" -> "run 2.7s" on line 30.
# Durations (from file times): 2.2, 2.6, 5.6, 1.9, 8.7, 15.0, 81.4, 237.1, 248.5 s in the order above.
