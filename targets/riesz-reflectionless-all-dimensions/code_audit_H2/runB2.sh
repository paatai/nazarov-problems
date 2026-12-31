#!/bin/bash
# Curated by Paata Ivanisvili: complete verification of B2; the three tasks that fail with one subinterval of s are replaced by the same tasks with four subintervals
P=B2; NS=5; D=/tmp/H2/b2; mkdir -p $D
{ for n in 0 a b i; do echo "${P}_$n.txt X -34 $NS"; echo "${P}_$n.txt I 27 $NS"; echo "${P}_$n.txt O -40 $NS"; done
  echo "${P}_0.txt M ${P}_a.txt 8"; echo "${P}_a.txt M ${P}_b.txt 8"; echo "${P}_b.txt M ${P}_i.txt 8"
  for n in 0 i a b; do if [ $n = 0 -o $n = i ]; then M=1; else M=$NS; fi
   for i in $(seq 0 $((M-1))); do for r in "-40 -20" "-19 -13" "-12 -9" "-8 -6" "-5 -5" "-4 -4" "-3 -3" "-2 -2" "-1 -1" "0 0" "1 1" "2 3" "4 6" "7 10" "11 26"; do if [ $n = i -a \( "$r" = "-40 -20" -o "$r" = "11 26" \) ]; then for k in 0 1 2 3; do echo "${P}_$n.txt B 0 $r 4 $k $((k+1))"; done; else echo "${P}_$n.txt B 0 $r $M $i $((i+1))"; fi; done
     for r in "-34 -13" "-12 -8" "-7 -5" "-4 -3" "-2 -2"; do if [ $n = 0 -a "$r" = "-34 -13" ]; then for k in 0 1 2 3; do echo "${P}_$n.txt B 1 $r 4 $k $((k+1))"; done; else echo "${P}_$n.txt B 1 $r $M $i $((i+1))"; fi; done; done; done; } > $D/tasks
nl -w3 -nrz $D/tasks | xargs -P 1 -L 1 bash -c 'n=$0; echo "# $@" > '$D'/out_$n; ./verify_B "$@" >> '$D'/out_$n 2>&1; echo "exit $?" >> '$D'/out_$n'; echo finished > $D/done
