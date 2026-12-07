#!/bin/bash
# usage: run_batch.sh CORE S NPU REGIONS LOG
cd "$(dirname "$0")"
taskset -c "$1" python3 lp_axisym.py "$2" "$4" "$3" >> "$5" 2>&1
