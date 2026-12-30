#!/bin/bash
# Curated by Paata Ivanisvili
# production loop: one slot job of at most about 20 minutes at a time; the slot is released (8 seconds) between the jobs.  usage: ./prodloop.sh n:theta:b0:dC:dr[:kw] ...   (kw a python dict, e.g. dict(letw=False))
cd /tmp/work112B/n14/v4; SL=/tmp/work112B/bin/slot
for spec in "$@"; do
  IFS=: read n th b0 dC dr kw <<< "$spec"
  [ -f ../axial_n$n.json ] || { (cd ..; $SL python3 axcert.py $n >> v4/prod_n$n.log 2>&1); sleep 8; }
  if [ ! -f bal_n$n.done ]; then
    while true; do $SL python3 prodb.py $n $th $b0 bal_n$n 1080 >> prod_n$n.log 2>&1; rc=$?; sleep 8; [ $rc -ne 10 ] && break; done; [ $rc -eq 0 ] && touch bal_n$n.done
  fi
  while true; do $SL python3 prod5.py $n $th $dC $dr n$n 1080 "${kw:-dict()}" >> prod_n$n.log 2>&1; rc=$?; sleep 8; [ $rc -ne 10 ] && break; done
  $SL ./finish4.sh $n $th $b0 > finish_n$n.log 2>&1; sleep 8
done
echo "prodloop finished: $@"
