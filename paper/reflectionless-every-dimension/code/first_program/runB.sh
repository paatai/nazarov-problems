#!/bin/bash
# Curated by Paata Ivanisvili
# usage: runB.sh prefix logfile ns nproc : complete verification of the four nodes prefix_0, prefix_a, prefix_b, prefix_i
P=$1; L=$2; NS=$3; NP=${4:-7}; D=$(mktemp -d); rm -f $L
{ for n in 0 a b i; do echo "${P}_$n.txt X -34 $NS"; echo "${P}_$n.txt I 27 $NS"; echo "${P}_$n.txt O -40 $NS"; done
  echo "${P}_0.txt M ${P}_a.txt 8"; echo "${P}_a.txt M ${P}_b.txt 8"; echo "${P}_b.txt M ${P}_i.txt 8"
  for n in a b 0 i; do if [ $n = 0 -o $n = i ]; then M=1; else M=$NS; fi
   for i in $(seq 0 $((M-1))); do for r in "-40 -20" "-19 -13" "-12 -9" "-8 -6" "-5 -5" "-4 -4" "-3 -3" "-2 -2" "-1 -1" "0 0" "1 1" "2 3" "4 6" "7 10" "11 26"; do echo "${P}_$n.txt B 0 $r $M $i $((i+1))"; done; for r in "-34 -13" "-12 -8" "-7 -5" "-4 -3" "-2 -2"; do echo "${P}_$n.txt B 1 $r $M $i $((i+1))"; done; done; done; } > $D/tasks
nl -w3 -nrz $D/tasks | xargs -P $NP -L 1 bash -c 'n=$0; echo "# $@" > '$D'/out_$n; ./verify_B "$@" >> '$D'/out_$n 2>&1; echo "exit $?" >> '$D'/out_$n'
cat $D/out_* > $L; echo "tasks $(wc -l < $D/tasks), exit 0: $(grep -c '^exit 0$' $L), failures: $(grep -c -E 'FAIL|NOT VERIFIED|division|log of|not allowed|bad' $L)" | tee -a $L
