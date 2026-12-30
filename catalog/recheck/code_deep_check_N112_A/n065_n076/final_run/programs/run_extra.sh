#!/bin/bash
# Curated by Paata Ivanisvili
# additional run (not asked for): second program for the interior position and second cover test of the second hostile reader, on the certificates of run 1; starts when run 2 is finished
while ! grep -q "^end" /tmp/final/run_asis.log; do sleep 2; done
echo "start $(TZ=America/Los_Angeles date '+%Y-%m-%d %H:%M:%S PT')"
export PYTHONPATH=/tmp/w65/work112A/pylib:/tmp/final/extra/pylib OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; cd /tmp/final/extra/second_interior; C=/tmp/final/repaired/final_65_76/certs
for f in "line0_second.py" "vlines_second.py" "cbound_second.py 65 76" "scalars_second.py" "transport_second.py"; do echo "== $f"; python3 $f 2>&1 | tail -n 14; done
echo "== verify_J.py"; (cd ../v && python3 verify_J.py cert_J.json 2>&1 | tail -n 4)
for n in 65 66 67 68 69 70 71 72 73 74 75 76; do P=-; [ $n -lt 76 ] && P=planes/planes$n.json; python3 verify2.py $n $C/n${n}_interior.json $P all 8 > v2_$n.txt 2>&1; echo "$n $(tail -n 1 v2_$n.txt)"; done
echo "== cover2.py"; python3 cover2.py 65,66,67,68,69,70,71,72,73,74,75,76 2>&1 | tail -n 16
echo "end $(TZ=America/Los_Angeles date '+%Y-%m-%d %H:%M:%S PT')"
