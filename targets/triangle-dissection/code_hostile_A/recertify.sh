#!/bin/bash
# Hostile audit A: re-certify constructor A's UNSAT claims from scratch.
# For each instance: regenerate the CNF with the constructor's own generator (code_A/sat_model.py dimacs),
# compare its md5 with code_A/cert_log.txt, solve with standalone CaDiCaL 3.1.0 writing a DRAT proof,
# check the proof with drat-trim (default = backward mode), delete the proof.
# usage: recertify.sh LIMIT_SECONDS s n mode [s n mode ...]
# CNFs and proofs live in /tmp/hostileA/cert only; the summary is appended to code_hostile_A/recert_log.txt.
HERE=$(cd "$(dirname "$0")" && pwd)
SRC=$HERE/../code_A
CAD=/tmp/cadical/build/cadical
DT=/tmp/drat-trim/drat-trim
W=/tmp/hostileA/cert
LIM=$1; shift
mkdir -p $W
while [ $# -ge 3 ]; do
  s=$1; n=$2; mode=$3; shift 3
  base=$W/${mode}_s${s}_n${n}
  (cd $SRC && nice -n 10 timeout 600 python3 sat_model.py dimacs $s $n $mode $base.cnf) > $base.gen.log 2>&1
  md5=$(md5sum $base.cnf | cut -d' ' -f1)
  ref=$(grep -E "^[^ ]+ ${mode}\(s=$s,n=$n\):" $SRC/cert_log.txt | grep -oE "cnf md5 [0-9a-f]+" | head -1 | cut -d' ' -f3)
  if [ "$md5" == "$ref" ]; then mm="md5 MATCH"; else mm="md5 MISMATCH (ref $ref)"; fi
  hdr=$(grep -m1 "^p cnf" $base.cnf)
  t0=$(date +%s)
  nice -n 10 timeout $LIM $CAD -q $base.cnf $base.drat > $base.solve.log 2>&1
  rc=$?
  t1=$(date +%s)
  sz=$(stat -c %s $base.drat 2>/dev/null)
  if [ $rc -eq 20 ]; then
    res=$(nice -n 10 timeout $LIM $DT $base.cnf $base.drat -t 100000 2>&1 | tr '\r' '\n' | grep -E "^s " | tr '\n' ' ')
    [ -z "$res" ] && res="(no verdict; drat-trim timed out or failed)"
  else
    res="(not run: cadical exit $rc)"
  fi
  t2=$(date +%s)
  echo "$(date -u +%FT%TZ) ${mode}(s=$s,n=$n): [$hdr] cnf md5 $md5 $mm; cadical exit=$rc ($((t1-t0))s), proof ${sz} bytes; drat-trim(backward): $res ($((t2-t1))s)" >> "$HERE/recert_log.txt"
  rm -f $base.drat
done
