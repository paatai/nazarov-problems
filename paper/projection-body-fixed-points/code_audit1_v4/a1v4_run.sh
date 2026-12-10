#!/bin/sh
# Paper audit 1 (version 4): reruns both checks on one core; the json files are read as data only.
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
C=../code
timeout 1500 python3 a1v4_check.py $C/cert_uniform.json 11 > a1v4_check_output.txt 2>&1; echo "a1v4_check rc=$?"
timeout 900 python3 a1v4_lemmas.py $C/cert_P5_free_homog.json > a1v4_lemmas_output.txt 2>&1; echo "a1v4_lemmas rc=$?"
