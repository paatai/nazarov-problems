#!/bin/bash
# DRAT-certify UNSAT instances: CNF from sat_model.py, standalone CaDiCaL (proof), drat-trim (check).
# usage: certify.sh s n mode [s n mode ...]   (proofs and CNFs go to /tmp/tri/cert; summary appended to cert_log.txt)
HERE=$(cd "$(dirname "$0")" && pwd)
CAD=/tmp/cadical/build/cadical
DT=/tmp/drat-trim/drat-trim
mkdir -p /tmp/tri/cert
while [ $# -ge 3 ]; do
  s=$1; n=$2; mode=$3; shift 3
  base=/tmp/tri/cert/${mode}_s${s}_n${n}
  python3 "$HERE/sat_model.py" dimacs $s $n $mode $base.cnf > /dev/null
  t0=$(date +%s)
  $CAD -q $base.cnf $base.drat > $base.solve.log 2>&1
  rc=$?
  t1=$(date +%s)
  sz=$(stat -c %s $base.drat)
  res=$($DT $base.cnf $base.drat -t 100000 2>&1 | tr '\r' '\n' | grep -E "^s " | tr '\n' ' ')
  t2=$(date +%s)
  md5=$(md5sum $base.cnf | cut -d' ' -f1)
  echo "$(date -u +%FT%TZ) ${mode}(s=$s,n=$n): cadical exit=$rc ($((t1-t0))s), proof ${sz} bytes, drat-trim: $res ($((t2-t1))s), cnf md5 $md5" >> "$HERE/cert_log.txt"
  rm -f $base.drat
done
