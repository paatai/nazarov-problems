#!/usr/bin/env bash
# Paper audit 1 (version 5): rerun the fifth-pass scripts cited in Section 9.10 in a fresh temporary
# directory and compare their outputs with the stored ones in ../code/. Only reads ../code/.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
CODE="$HERE/../code"
T="$(mktemp -d /tmp/audit1v5_rerun_XXXXXX)"
cp "$CODE"/{check_E.py,polygons_G1_mon_L.py,ell_e_examples.py,r4_checks.py} "$T"/
cd "$T"
python3 check_E.py > check_E.out 2>&1 &
python3 polygons_G1_mon_L.py > polygons_G1_mon_L.out 2>&1 &
python3 ell_e_examples.py > ell_e_examples.out 2>&1 &
python3 r4_checks.py 5 > r4_checks_seed5.out 2>&1 &
python3 r4_checks.py 6 > r4_checks_seed6.out 2>&1 &
wait
echo "rerun directory: $T"
status=0
for pair in check_E:check_E polygons_G1_mon_L:polygons_G1_mon_L ell_e_examples:ell_e_examples \
            r4_checks_seed5:r4_checks_seed5 r4_checks_seed6:r4_checks_seed6; do
  out="${pair%%:*}.out"; ref="$CODE/${pair##*:}.txt"
  if diff <(grep -v -E '^(real|user|sys)[[:space:]]|^$' "$ref") <(grep -v '^$' "$out") > /dev/null; then
    echo "$out: identical to stored $(basename "$ref") (timing lines of the stored file ignored)"
  else
    echo "$out: DIFFERS from stored $(basename "$ref")"; status=1
  fi
done
echo "--- rerun outputs"
for f in check_E.out polygons_G1_mon_L.out ell_e_examples.out r4_checks_seed5.out r4_checks_seed6.out; do
  echo "== $f"; cat "$f"
done
exit $status
