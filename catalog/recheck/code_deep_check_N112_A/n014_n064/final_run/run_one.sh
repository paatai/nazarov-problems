#!/bin/bash
# Curated by Paata Ivanisvili
# bash run_one.sh n : final run of both final checkers for one dimension, only from the packed file certs_n.tgz
M=${N112_MIDDLE:?folder n112_middle}; R=/tmp/n112/run; n=$1; export PYTHONPATH=/tmp/n112/pylib OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
rm -rf $R/data_$n; mkdir -p $R/data_$n; cp $M/certs_$n.tgz $R/data_$n/ || exit 1; cd $R/data_$n; tar xzf certs_$n.tgz; D=$R/data_$n/certs_$n; O=$R/raw/n$n.txt
{ echo "Curated by Paata Ivanisvili"; echo "n = $n, start $(TZ=America/Los_Angeles date '+%Y-%m-%d %H:%M:%S') PT"; echo "archive md5: $(md5sum certs_$n.tgz)"; echo "files md5: $(cd certs_$n && md5sum n${n}_certs.jsonl* n${n}_state.json* n${n}_pre.jsonl* 2>/dev/null | tr '\n' ' ')"
  (cd $R && md5sum -c --quiet md5.txt && echo "programs md5: OK (checkers_final)" || echo "programs md5: CHANGED"); echo "--- checker 1"; (cd $R/checker1; BP5_DATA=$D python3 check_parallel.py $n 8; echo "exit code $?"); echo "--- checker 2"; (cd $R/checker2; python3 verify2_par.py $D $n 8; echo "exit code $?"); echo "end $(TZ=America/Los_Angeles date '+%H:%M:%S') PT"; } > $O 2>&1
