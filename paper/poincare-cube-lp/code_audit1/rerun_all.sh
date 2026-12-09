#!/bin/bash
# Paper audit 1: rerun the certification scripts of paper/poincare-cube-lp/code/ on a scratch copy
# and compare with the stored outputs.  Usage: bash rerun_all.sh /tmp/audit1_work/code OUTDIR
set -u
W=${1:-/tmp/audit1_work/code}
O=${2:-/tmp/audit1_work/out}
mkdir -p "$O"
cd "$W" || exit 1
FILES=results_crossover_n1000.json,testfun_asym_n2000.json,testfun_asym_n4000.json
PS=1.0,1.02,1.04,1.06,1.08,1.1,1.104,1.107,1.109,1.11,1.111

python3 r5_certify.py 20001 r5_F_n20001.txt > "$O/r5_run1.txt" 2>&1 &
python3 r5_certify.py 20001 r5_F_n20001.txt 1000000 1 5561/5000 1/20000 > "$O/r5_run2.txt" 2>&1 &
python3 cert_upper.py results_crossover_n1000.json 1.0 1.1 > "$O/cert_upper_1.0_1.1.txt" 2>&1 &
python3 cert_upper.py testfun_asym_n4000.json 1.1 1.1115 > "$O/cert_upper_1.1_1.1115.txt" 2>&1 &
python3 cert_upper.py testfun_asym_n4000.json 1.1115 1.1122 > "$O/cert_upper_1.1115_1.1122.txt" 2>&1 &
python3 cert_upper.py testfun_asym_n2000.json 1.1 1.109 > "$O/cert_upper_n2000_1.1_1.109.txt" 2>&1 &
wait
python3 cert_table.py $FILES $PS > "$O/cert_table_output.txt" 2>&1 &
python3 cert_table_exact.py $FILES $PS,1.1122 > "$O/cert_table_exact.txt" 2>&1 &
python3 check_A5.py > "$O/check_A5.txt" 2>&1 &
python3 r5_verify_full.py 20001 r5_F_n20001_values.txt 1000000 1 21/20 111/100 139/125 5561/5000 > "$O/r5_verify_full_output.txt" 2>&1 &
wait

{
  echo "== r5_certify run 1 vs stored (first block)"
  diff <(sed -n '1,5p' r5_certify_output.txt) "$O/r5_run1.txt" && echo IDENTICAL
  echo "== r5_certify run 2 vs stored (second block)"
  diff <(sed -n '8,12p' r5_certify_output.txt) "$O/r5_run2.txt" && echo IDENTICAL
  for f in cert_upper_1.0_1.1.txt cert_upper_1.1_1.1115.txt cert_upper_1.1115_1.1122.txt cert_upper_n2000_1.1_1.109.txt \
           cert_table_output.txt cert_table_exact.txt r5_verify_full_output.txt; do
    echo "== $f"; diff "$f" "$O/$f" && echo IDENTICAL
  done
  echo "== check_A5.txt (stored copy has 'time' lines)"
  diff <(grep -v -E '^(real|user|sys)' check_A5.txt | sed '/^$/d') <(sed '/^$/d' "$O/check_A5.txt") && echo IDENTICAL
} > "$O/diff_report.txt" 2>&1
cat "$O/diff_report.txt"
