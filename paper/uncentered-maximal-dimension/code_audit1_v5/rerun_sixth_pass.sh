#!/usr/bin/env bash
# Paper audit 1 of version 5: rerun the eight sixth-pass scripts of code/ from a fresh copy,
# single-threaded at low priority, and compare with the stored outputs (the trailing line
# "EXIT 0" of the four hostile outputs is removed before comparing).
# Usage: bash rerun_sixth_pass.sh [workdir]   (default: /tmp/audit1_v5_rerun_<timestamp>)
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
CODE="$HERE/../code"
W="${1:-/tmp/audit1_v5_rerun_$(date -u +%Y%m%d_%H%M%S)}"
mkdir -p "$W"
for f in check_F1_outside_mass.py irregular_2d.py caps_highdim.py poly_caps_sym.py \
         cube_lemmas.py consistency_F4_Hb.py check_ray_flow.py mc_outside_mass.py; do
  cp "$CODE/$f" "$W/"
done
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
cd "$W"
SUMMARY="$W/summary.txt"
: > "$SUMMARY"
python3 -c 'import sys, numpy, scipy; print("python", sys.version.split()[0], "numpy", numpy.__version__, "scipy", scipy.__version__)' >> "$SUMMARY"
total=0
for pair in check_F1_outside_mass:check_F1_outside_mass_output.txt \
            consistency_F4_Hb:consistency_F4_Hb.txt \
            poly_caps_sym:poly_caps_sym.txt \
            cube_lemmas:cube_lemmas.txt \
            irregular_2d:irregular_2d.txt \
            caps_highdim:caps_highdim.txt \
            check_ray_flow:check_ray_flow_out.txt \
            mc_outside_mass:mc_outside_mass_out.txt; do
  s="${pair%%:*}"; stored="${pair##*:}"
  t0=$(date +%s.%N)
  nice -n 10 timeout 900 python3 "$s.py" > "audit1_rerun_$s.txt" 2> "audit1_rerun_$s.err"
  rc=$?
  t1=$(date +%s.%N)
  dt=$(python3 -c "print(f'{$t1-$t0:.1f}')")
  total=$(python3 -c "print(f'{$total+$dt:.1f}')")
  sed '${/^EXIT 0$/d}' "$CODE/$stored" > "stored_$s.txt"
  if cmp -s "stored_$s.txt" "audit1_rerun_$s.txt"; then same=identical; else same=DIFFERENT; fi
  if cmp -s "$CODE/v5_rerun_$s.txt" "audit1_rerun_$s.txt"; then same5=identical; else same5=DIFFERENT; fi
  errsize=$(stat -c %s "audit1_rerun_$s.err")
  md5=$(md5sum "audit1_rerun_$s.txt" | cut -d' ' -f1)
  echo "$s exit=$rc time=${dt}s stderr_bytes=$errsize md5=$md5 vs_stored(minus EXIT 0)=$same vs_v5_rerun=$same5" >> "$SUMMARY"
done
echo "total=${total}s" >> "$SUMMARY"
echo "workdir=$W" >> "$SUMMARY"
cat "$SUMMARY"
