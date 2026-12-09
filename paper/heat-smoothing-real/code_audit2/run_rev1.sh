#!/bin/bash
# Paper auditor 2, confirmation round: rerun code/table1_quantiles.py and code/check_int_krawtchouk.py, then the exact check.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
A=/workspace/paper/heat-smoothing-real/code_audit2
cd /workspace/paper/heat-smoothing-real/code
{ time nice -n 10 python3 table1_quantiles.py ; } > $A/rev1_rerun_table1_quantiles.txt 2>&1
{ time nice -n 10 python3 check_int_krawtchouk.py ; } > $A/rev1_rerun_check_int_krawtchouk.txt 2>&1
cd $A
{ time nice -n 10 python3 table1_rev1_check.py ; } > $A/table1_rev1_check.txt 2>&1
echo DONE > $A/rev1.done
