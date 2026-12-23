#!/bin/bash
# Reproduces every file of this folder that contains results. Needs g++, python3 with numpy; one process, about 3 minutes of processor time.
# usage: ./run_all.sh OUTDIR
set -e
cd "$(dirname "$0")"; S="$PWD"; O="${1:?output folder}"; mkdir -p "$O"; O="$(cd "$O" && pwd)"
export OPENBLAS_NUM_THREADS=1
g++ -O2 -march=native -frounding-math -I "$S" -o "$O/inverse_square" "$S/inverse_square.cpp"
g++ -O2 -march=native -frounding-math -I "$S" -o "$O/window" "$S/window.cpp"
cd "$O"
# first program (directed rounding)
nice -n 10 ./inverse_square 1 1.283203125 8 1.154 3 18 1 2 > inverse_square_A.txt 2>/dev/null
nice -n 10 ./inverse_square 1.2880859375 1.49609375 9 1.154 3 18 1 2 > inverse_square_B.txt 2>/dev/null
nice -n 10 ./window 1 1.49609375 1.5 13 17 1 1 > window_1.txt
nice -n 10 ./window 2 1.283203125 1.2880859375 12 15 3 1 > window_2.txt
cat inverse_square_A.txt inverse_square_B.txt > inverse_square_intervals.txt
grep -hE "^window|^ok" window_1.txt window_2.txt > window_intervals.txt
# second program (default rounding, safety factors) on the slope intervals found by the first one
for w in 1 2; do awk '/^ok/{gsub(/[\[\],]/," ");print $2,$3}' window_$w.txt > window_$w.iv; done
nice -n 10 python3 "$S/verify2.py" W1 window_1.iv > verify2_window_1.txt
nice -n 10 python3 "$S/verify2.py" W2 window_2.iv > verify2_window_2.txt
nice -n 10 python3 "$S/verify2.py" T1 inverse_square_A.txt inverse_square_B.txt > verify2_inverse_square.txt
# the constant
python3 "$S/constant.py" > constant.txt
tail -qn 1 inverse_square_A.txt inverse_square_B.txt; grep -h "^window" window_intervals.txt
tail -qn 1 verify2_window_1.txt verify2_window_2.txt verify2_inverse_square.txt; cat constant.txt
