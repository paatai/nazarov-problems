#!/bin/bash
# Curated by Paata Ivanisvili
export OPENBLAS_NUM_THREADS=1 PYTHONWARNINGS=ignore
{ echo "Curated by Paata Ivanisvili"; echo "Output of run_all.sh (paper audit 1)"
  echo; echo "== check_fast.py"; python3 check_fast.py
  echo; echo "== run_random.py 1 6000, run_random.py 2 6000"; python3 run_random.py 1 6000; python3 run_random.py 2 6000
  echo; echo "== run_tight.py 11 2500, run_tight.py 12 2500"; python3 run_tight.py 11 2500; python3 run_tight.py 12 2500
  echo; echo "== run_equality.py"; python3 run_equality.py
  echo; echo "== check_section4.py"; python3 check_section4.py
  echo; echo "== check_cone.py"; python3 check_cone.py; } > results.txt 2> /tmp/aud_dil/run_all.err
echo done >> /tmp/aud_dil/run_all.err
