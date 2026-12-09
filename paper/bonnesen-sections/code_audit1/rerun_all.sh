#!/bin/bash
# Auditor 1: rerun the ten scripts of code/ that have stored outputs, plus the Lemma V search for s=2, L=3..13,
# in a scratch copy, and compare with the stored .txt files. Results go to code_audit1/rerun_diff.txt.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
SRC=/workspace/paper/bonnesen-sections/code
OUT=/workspace/paper/bonnesen-sections/code_audit1
W=/tmp/audit1-rerun
rm -rf "$W" && mkdir -p "$W" && cp "$SRC"/*.py "$SRC"/*.sh "$W"/ && cd "$W"
REPORT="$OUT/rerun_diff.txt"
: > "$REPORT"
for s in check_R2_groups check_R3_defect check_R4_topdegree defect_check indep_defect indep_topdegree \
         misc_checks multipliers topdegree_check vformula_check; do
  t0=$(date +%s)
  nice -n 10 python3 "$s.py" > "$s.txt" 2> "$s.err"
  rc=$?
  t1=$(date +%s)
  if cmp -s "$s.txt" "$SRC/$s.txt"; then verdict="IDENTICAL"; else verdict="DIFFERENT"; fi
  echo "$s.py: exit $rc, $((t1 - t0)) s, output vs stored $s.txt: $verdict (md5 $(md5sum < "$s.txt" | cut -c1-32))" >> "$REPORT"
  if [ "$verdict" = "DIFFERENT" ]; then diff "$SRC/$s.txt" "$s.txt" | head -40 >> "$REPORT"; fi
done
: > lemmaV_s2_rerun.txt
for L in 3 5 7 9 11 13; do
  nice -n 10 python3 lemmaV_search.py $L 2 6 2>&1 | grep -E "RESULT" >> lemmaV_s2_rerun.txt
done
grep RESULT "$SRC/lemmaV_results_s2.txt" | head -6 > lemmaV_s2_stored.txt
if cmp -s lemmaV_s2_rerun.txt lemmaV_s2_stored.txt; then v="IDENTICAL"; else v="DIFFERENT"; fi
echo "lemmaV_search.py L=3..13 s=2 (6 starts): RESULT lines vs stored lemmaV_results_s2.txt: $v" >> "$REPORT"
if [ "$v" = "DIFFERENT" ]; then diff lemmaV_s2_stored.txt lemmaV_s2_rerun.txt >> "$REPORT"; fi
cp lemmaV_s2_rerun.txt "$OUT/lemmaV_s2_rerun.txt"
echo "DONE" >> "$REPORT"
