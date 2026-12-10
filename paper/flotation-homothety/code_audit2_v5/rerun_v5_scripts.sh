#!/usr/bin/env bash
# Auditor 2, version 5: rerun the four scripts added in version 5 from a fresh /tmp copy,
# on one thread, and compare each output byte for byte with the stored file in code/.
set -u
SRC=/workspace/paper/flotation-homothety/code
RUN=/tmp/a2v5_run
rm -rf "$RUN" && mkdir -p "$RUN"
for f in constants_E.py constants_hostile_E.py constants_blind_E.py certify.py; do cp "$SRC/$f" "$RUN/"; done
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 FLINT_NUM_THREADS=1
cd "$RUN"
echo "python: $(python3 --version)"
python3 -c "import mpmath, numpy, flint; print('mpmath', mpmath.__version__, 'numpy', numpy.__version__, 'python-flint', flint.__version__)"
run() {  # $1 script, $2 'self' if the script writes its own output file
  local s=$1 o=${1%.py}_output.txt t0 t1 rc
  t0=$(date +%s%N)
  if [ "$2" = self ]; then taskset -c 0 python3 "$s" > "${s%.py}.stdout" 2> "${s%.py}.err"; rc=$?
  else taskset -c 0 python3 "$s" > "$o" 2> "${s%.py}.err"; rc=$?; fi
  t1=$(date +%s%N)
  printf '%s: exit %s, %d ms, stderr %s bytes, ' "$s" "$rc" "$(( (t1 - t0) / 1000000 ))" "$(stat -c %s "${s%.py}.err")"
  if cmp -s "$o" "$SRC/$o"; then echo "output identical to code/$o"; else echo "OUTPUT DIFFERS from code/$o"; diff "$o" "$SRC/$o" | head -20; fi
}
run constants_E.py self
run constants_hostile_E.py stdout
run constants_blind_E.py stdout
run certify.py stdout
echo "--- md5 and sizes of the version-5 files in code/ ---"
cd "$SRC" && for f in constants_E.py constants_E_output.txt constants_hostile_E.py constants_hostile_E_output.txt constants_blind_E.py constants_blind_E_output.txt certify.py certify_output.txt README.md; do printf '%s  %s  %s\n' "$(md5sum "$f" | cut -d' ' -f1)" "$(stat -c %s "$f")" "$f"; done
echo "files in code/: $(ls -1 | wc -l); largest: $(ls -S -l | sed -n 2p | awk '{print $5, $9}')"
