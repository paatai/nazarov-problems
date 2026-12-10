#!/bin/bash
# Paper audit 2: batch comparisons (one core each batch, nice -n 10). Output: compare_count_log.txt, compare_status_log.txt
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
if [ "$1" == "count" ]; then
  : > compare_count_log.txt
  for a in "2 2 bary" "2 3 bary" "2 4 bary" "2 6 bary" "2 8 bary" "2 12 bary" "2 24 bary" "2 2 unit" "2 4 unit" "3 3 unit" "4 2 unit" "4 4 unit" "4 8 unit" "5 5 unit" "3 54 bary"; do
    nice -n 10 timeout 1200 python3 compare.py count $a 20000 >> compare_count_log.txt 2>&1
  done
else
  : > compare_status_log.txt
  for a in "3 2 bary" "3 3 bary" "3 6 bary" "3 9 bary" "3 18 bary" "3 27 bary" "4 2 bary" "4 3 bary" "4 4 bary" "4 6 bary" "4 8 bary" "4 12 bary" "4 16 bary" "4 24 bary" "4 32 bary" "4 48 bary" "5 2 bary" "5 3 bary" "5 5 bary" "5 6 bary" "5 10 bary" "5 15 bary" "5 25 bary" "5 30 bary" "5 50 bary" "5 75 bary" "4 2 unit" "5 5 unit" "6 2 unit" "6 3 unit" "6 4 unit" "6 9 unit" "6 12 unit" "6 18 unit"; do
    nice -n 10 timeout 600 python3 compare.py status $a 240 >> compare_status_log.txt 2>&1
  done
fi
echo "done $(date -u +%FT%TZ)" >> compare_$1_log.txt
