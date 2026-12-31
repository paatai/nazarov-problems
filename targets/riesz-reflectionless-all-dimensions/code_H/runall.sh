#!/bin/bash
# Curated by Paata Ivanisvili
# usage: runall.sh cert.txt logfile ns nproc      complete verification of one certificate
C=$1; L=$2; NS=$3; NP=${4:-7}; D=$(mktemp -d); rm -f $L
{ echo "E $NS"; echo "X -24 $NS"; echo "I 27 $NS"; echo "O -30 $NS"
  for i in $(seq 0 $((NS-1))); do for r in "-30 -20" "-19 -13" "-12 -9" "-8 -6" "-5 -5" "-4 -4" "-3 -3" "-2 -2" "-1 -1" "0 0" "1 1" "2 3" "4 6" "7 10" "11 26"; do echo "B 0 $r $NS $i $((i+1))"; done; for r in "-24 -13" "-12 -8" "-7 -5" "-4 -3" "-2 -2"; do echo "B 1 $r $NS $i $((i+1))"; done; done; } > $D/tasks
nl -w3 -nrz $D/tasks | xargs -P $NP -L 1 bash -c 'n=$0; ./verify_A '$C' "$@" > '$D'/out_$n 2>&1; echo "exit $?" >> '$D'/out_$n'
cat $D/out_* > $L; echo "tasks $(wc -l < $D/tasks), exit 0: $(grep -c '^exit 0$' $L), VERIFIED lines: $(grep -c ' VERIFIED' $L), failures: $(grep -c -E 'FAIL|NOT VERIFIED|division|log of|not allowed' $L)" | tee -a $L
