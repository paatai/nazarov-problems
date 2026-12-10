#!/bin/bash
# Solve my independent encoding (my_model.py) of F_mode(s,n) with standalone CaDiCaL; CNFs in /tmp only.
# usage: run_mine.sh LIMIT_SECONDS s n mode [s n mode ...]; results appended to code_hostile_A/mine_log.txt
HERE=$(cd "$(dirname "$0")" && pwd)
CAD=/tmp/cadical/build/cadical
W=/tmp/hostileA/mine
LIM=$1; shift
mkdir -p $W
while [ $# -ge 3 ]; do
  s=$1; n=$2; mode=$3; shift 3
  f=$W/${mode}_s${s}_n${n}.cnf
  gen=$(cd $HERE && nice -n 10 timeout 1200 python3 my_model.py $s $n $mode $f 2>&1 | tail -1)
  t0=$(date +%s)
  res=$(nice -n 10 timeout $LIM $CAD -q $f 2>&1 | grep -E "^s " | head -1)
  rc=$?
  t1=$(date +%s)
  [ -z "$res" ] && res="s UNKNOWN (timeout ${LIM}s)"
  echo "$(date -u +%FT%TZ) $gen; cadical: $res ($((t1-t0))s)" >> $HERE/mine_log.txt
  rm -f $f
done
