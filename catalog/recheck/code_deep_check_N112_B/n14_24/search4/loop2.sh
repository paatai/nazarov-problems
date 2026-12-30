#!/bin/bash
# Curated by Paata Ivanisvili
# production loop with alldim.py: slot jobs of at most about 19 minutes, the slot is released for 8 seconds between the jobs.  The list of dimensions is read from specs.txt before every job (n:theta:b0:dC:dr:kw)
cd /tmp/work112B/n14/v4
while true; do /tmp/work112B/bin/slot bash -c 'exec python3 -u alldim.py 1080 $(grep -v "^#" specs.txt)' >> prod_all.log 2>&1; rc=$?; sleep 8; [ $rc -ne 10 ] && break; done
echo "# loop2 finished with code $rc" >> prod_all.log
