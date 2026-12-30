#!/bin/bash
# Curated by Paata Ivanisvili
# ./finish.sh n [k] : merge the parts (if there are parts), repair, cover test, complete check with k processes (release/code/check_parallel.py)
cd "$(dirname "$0")"
if [ -d ../data/part_n$1_0 ] && [ ! -f ../data/merged_n$1 ]; then python3 parts.py merge $1 >> ../data/log_n$1.txt 2>&1 || exit 3; touch ../data/merged_n$1; fi
python3 repair.py $1 >> ../data/log_n$1.txt 2>&1 || exit 4
if [ $1 -ge 40 ]; then python3 check_cover.py $1 0 0 > ../data/cover_n$1.txt 2>&1; date >> ../data/cover_n$1.txt; fi
python3 check_parallel.py $1 ${2:-6} > ../data/chk_n$1.tmp 2>&1; mv ../data/chk_n$1.tmp ../data/check_n$1.txt
