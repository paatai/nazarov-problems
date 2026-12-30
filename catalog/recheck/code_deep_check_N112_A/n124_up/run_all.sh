# Curated by Paata Ivanisvili
# Complete verification from a fresh copy of this folder.  Output: logs/final.log          usage: bash run_all.sh
# Needed: python3 with python-flint, a C++17 compiler, IEEE double arithmetic (x86-64).  The variables PY and CXX may name other programs.
cd "$(dirname "$0")" || exit 1
PY=${PY:-python3}; CXX=${CXX:-g++}; bad=0; TIMEFORMAT='== cpu %U s'; mkdir -p logs
run() { echo; echo "== $1"; shift; time "$@"; local rc=$?; [ $rc -eq 0 ] || { echo "== FAILED, exit code $rc"; bad=1; }; }
{
  echo "Curated by Paata Ivanisvili"
  echo "Complete verification for every dimension N>=124 (see README.md)"
  cd code
  run "P.3   interior_check.py" $PY interior_check.py
  run "R.0a  scalar_facts.py" $PY scalar_facts.py
  run "R.8   check_kernels.py" $PY check_kernels.py
  run "(9.5) trace_identities.py 116 247" $PY trace_identities.py 116 247
  run "(8.3) cmp_table.py 116 247 ../cert/cmp.txt" $PY cmp_table.py 116 247 ../cert/cmp.txt
  run "Part U, every N>=200: prove_unbounded.py 200 76" $PY prove_unbounded.py 200 76
  run "Part U, every N>=248 (comparison with the printed value): prove_unbounded.py 248 38" $PY prove_unbounded.py 248 38
  cd ../cpp
  run "compile verify.cpp" $CXX -O2 -std=c++17 -frounding-math -ffp-contract=off -o verify verify.cpp
  run "Part R, 124<=N<=199: verify 124 199 ../cert/cmp.txt ../cert/cells/c_*.txt" ./verify 124 199 ../cert/cmp.txt ../cert/cells/c_*.txt
  cd ..
  echo
  if [ $bad -eq 0 ]; then echo "RESULT: all parts succeeded, every dimension N>=124 is proved (up to the inputs (I1)-(I5) of PROOFS.md)."; else echo "RESULT: NOT COMPLETE."; fi
  echo; echo "md5 of the files used:"
  md5sum code/{interior_check,scalar_facts,check_kernels,trace_identities,cmp_table,prove_unbounded}.py cpp/{ival,chain,rowlp,cell,certio}.hpp cpp/verify.cpp cert/cmp.txt cert/cells/*.txt
} > logs/final.log 2>&1
grep "^RESULT" logs/final.log
exit $bad
