#!/bin/bash
cd /tmp/audit2/code
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for s in check_R2_groups check_R3_defect check_R4_topdegree defect_check indep_defect indep_topdegree misc_checks multipliers topdegree_check vformula_check; do
  ( start=$(date +%s); python3 $s.py > $s.rerun.txt 2>&1; echo "$s exit=$? time=$(( $(date +%s)-start ))s" >> /tmp/audit2/run_times.txt ) &
done
wait
echo ALLDONE >> /tmp/audit2/run_times.txt
