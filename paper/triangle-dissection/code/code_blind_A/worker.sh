#!/bin/bash
# usage: worker.sh LOG TIMEOUT CNF...   (runs each CNF with LRAT proof + lrat-check, one at a time)
LOG=$1; TO=$2; shift 2
DIR=$(dirname "$0")
for f in "$@"; do
  python3 "$DIR/run.py" "$f" --lrat --solve-timeout "$TO" --check-timeout 1200 --log "$LOG" > /dev/null 2>&1
done
echo "worker done $(date)" >> "$LOG.done"
