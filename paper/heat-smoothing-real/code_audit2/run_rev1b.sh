#!/bin/bash
# Paper auditor 2, confirmation round: exact Table 1 check (after fixing the sign handling of the integer conversion).
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd /workspace/paper/heat-smoothing-real/code_audit2
{ time nice -n 10 python3 table1_rev1_check.py ; } > table1_rev1_check.txt 2>&1
echo DONE > rev1b.done
