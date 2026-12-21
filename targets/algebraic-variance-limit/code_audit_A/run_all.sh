#!/bin/bash
# Evidence only. Two lanes (2 cores), nice -n 10. Outputs go to /tmp/avl_audit/mc/.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
D=$(dirname "$0")
O=/tmp/avl_audit/mc
mkdir -p $O
(
  for d in 40 41 80 81 160; do nice -n 10 python3 $D/torus_mc.py 1 $d 3000 $((1000+d)) > $O/b1_d$d.txt; done
  nice -n 10 python3 $D/torus_mc.py 1 80 300 7080 6 > $O/res_d80_ppl6.txt
  nice -n 10 python3 $D/torus_mc.py 1 80 300 7080 12 > $O/res_d80_ppl12.txt
) &
(
  for d in 40 41 80 81; do nice -n 10 python3 $D/torus_mc.py 2 $d 3000 $((2000+d)) > $O/b2_d$d.txt; done
  nice -n 10 python3 $D/torus_mc.py 1 161 3000 1161 > $O/b1_d161.txt
) &
wait
echo done > $O/ALL_DONE
