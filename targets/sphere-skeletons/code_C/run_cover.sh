#!/bin/bash
# certified cover of the window 0 <= Re k <= 0.75, 0 <= Im k <= 0.5, -1 <= log rho <= 1, in slabs of log rho
cd "$(dirname "$0")"
for slab in "-1.0 -0.5" "-0.5 0.0" "0.0 0.5" "0.5 1.0"; do
  set -- $slab
  PYTHONPATH=. timeout 900 nice -n 10 python3 cover2.py 0 0.75 12 0 0.5 8 $1 $2 2 3 cover_l${1}_${2}.txt 2 >> run_cover.log 2>&1
  echo "slab $1 $2 exit $?" >> run_cover.log
done
