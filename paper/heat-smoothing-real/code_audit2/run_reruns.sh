#!/bin/bash
# Reruns of the p = 6 certificate (W cells, P cells, six-digit bounds), single-threaded at nice 10.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/workspace/paper/heat-smoothing-real/code/exact_p6_check.py
cd /workspace/paper/heat-smoothing-real/code_audit2
{ time nice -n 10 python3 $S 1600:512:0.36722 800:128:0.361404:P ; } > audit2_rerun_paper_usage.txt 2>&1
{ time nice -n 10 python3 $S 100:32:0.468976 200:64:0.425939 400:128:0.397732 800:256:0.379138 1600:512:0.36722 400:96:0.373105:P 800:128:0.361404:P ; } > audit2_rerun_sixdigit.txt 2>&1
{ time nice -n 10 python3 $S 400:96:10/26:P 800:128:10/26:P 1600:512:0.3673 ; } > audit2_rerun_audit_bounds.txt 2>&1
echo DONE > reruns.done
