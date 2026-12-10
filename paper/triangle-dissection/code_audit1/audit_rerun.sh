#!/bin/bash
# Paper auditor 1: reruns from a fresh copy of code/ in /tmp (nothing is written into code/).
#  (1) the paper's own run_checks.sh, run inside the copy (its log goes to the copy);
#  (2) a direct regeneration of the six main CNFs with sat_model.py dimacs (md5 + header);
#  (3) the blind encoder enc.py for the five base formulas (--chars) and F_unit(7,7) v1/v2.
# usage: bash audit_rerun.sh   (writes audit_rerun_log.txt next to this script)
HERE=$(cd "$(dirname "$0")" && pwd)
SRC=$(cd "$HERE/../code" && pwd)
W=$(mktemp -d /tmp/tri-audit1-XXXXXX)
cp -r "$SRC" "$W/code"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
LOG=$HERE/audit_rerun_log.txt
echo "audit rerun started $(date -u +%FT%TZ) in $W; $(python3 --version 2>&1)" > "$LOG"
echo "== (1) run_checks.sh from the copy" >> "$LOG"
( cd "$W/code" && nice -n 10 bash run_checks.sh ) >> "$LOG" 2>&1
echo "run_checks.sh exit $?" >> "$LOG"
grep -c '^== ' "$W/code/rerun_log.txt" | sed 's/^/steps: /' >> "$LOG"
grep '^== ' "$W/code/rerun_log.txt" >> "$LOG"
echo "---- full log of the copy:" >> "$LOG"
cat "$W/code/rerun_log.txt" >> "$LOG"
echo "== (2) direct regeneration of the six main CNFs" >> "$LOG"
cd "$W/code/code_A"
for args in "7 7 unit" "7 7 bary" "7 14 bary" "7 21 bary" "7 42 bary" "11 11 unit"; do
  set -- $args
  out="$W/main_$3_$1_$2.cnf"
  nice -n 10 python3 sat_model.py dimacs $1 $2 $3 "$out" > /dev/null
  printf '%s(s=%s,n=%s): %s | %s\n' "$3" "$1" "$2" "$(grep -m1 '^p cnf' "$out")" "$(md5sum < "$out" | cut -d' ' -f1)" >> "$LOG"
  rm -f "$out"
done
echo "== (3) blind encoder" >> "$LOG"
cd "$W/code/code_blind_A"
for args in "unit 7 7 --no-anchor" "unit 7 7" "bary 7 7 --chars" "bary 7 14 --chars" "bary 7 21 --chars" "bary 7 42 --chars" "unit 11 11 --chars"; do
  set -- $args
  out="$W/blind_$1_$2_$3.cnf"
  nice -n 10 python3 enc.py $1 $2 $3 --out "$out" ${4:-} > /dev/null
  printf 'blind %s: %s | %s\n' "$args" "$(grep -m1 '^p cnf' "$out")" "$(md5sum < "$out" | cut -d' ' -f1)" >> "$LOG"
  rm -f "$out" "$out.meta.json"
done
rm -rf "$W"
echo "audit rerun finished $(date -u +%FT%TZ)" >> "$LOG"
