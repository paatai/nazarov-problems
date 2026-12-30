#!/bin/bash
# Curated by Paata Ivanisvili
# n = 14..40 with the final checkers; data only from n112_A.tgz (folder code_deep_check_N112_A/n014_n040/data)
M=${N112_MIDDLE:?folder n112_middle}; R=/tmp/n112/run; export PYTHONPATH=/tmp/n112/pylib OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
while ! grep -q finished $R/progress.txt 2>/dev/null; do sleep 5; done
rm -rf $R/old; mkdir -p $R/old; cd $R/old; cp $M/n112_A.tgz .; tar xzf n112_A.tgz code_deep_check_N112_A/n014_n040/data; D=$R/old/code_deep_check_N112_A/n014_n040/data; O1=$R/raw/n14_n40_checker1.txt; O2=$R/raw/n14_n40_checker2.txt
H="archive md5: $(md5sum n112_A.tgz)"; P=$(cd $R && md5sum -c --quiet md5.txt && echo "programs md5: OK (checkers_final)" || echo "programs md5: CHANGED")
{ echo "Curated by Paata Ivanisvili"; echo "n = 14 to 40, checker 1, start $(TZ=America/Los_Angeles date '+%Y-%m-%d %H:%M:%S') PT"; echo "$H"; echo "$P"; } > $O1
(cd $D && md5sum n*_certs.jsonl.xz n*_pre.jsonl.xz n*_state.json.xz) > $R/raw/n14_n40_data_md5.txt
(cd $R/checker1; BP5_DATA=$D python3 check_parallel.py all 14 40 8; echo "exit code $?") >> $O1 2>&1; echo "end $(TZ=America/Los_Angeles date '+%H:%M:%S') PT" >> $O1
{ echo "Curated by Paata Ivanisvili"; echo "n = 14 to 40, checker 2 (one process per dimension, 8 at the same time), start $(TZ=America/Los_Angeles date '+%Y-%m-%d %H:%M:%S') PT"; echo "$H"; echo "$P"; } > $O2
mkdir -p $R/old/out; cd $R/checker2; for n in 35 34 33 32 31 38 40 39 36 37 30 29 28 23 27 26 25 24 22 21 20 19 18 17 16 15 14; do echo $n; done | xargs -P 8 -I{} sh -c "python3 verify2_cov.py -d $D {} > $R/old/out/{}.txt 2>&1; echo \"exit code \$?\" >> $R/old/out/{}.txt"
for n in $(seq 14 40); do cat $R/old/out/$n.txt; done >> $O2; echo "end $(TZ=America/Los_Angeles date '+%H:%M:%S') PT" >> $O2; echo old finished >> $R/progress.txt
