#!/bin/bash
# Reader A, N038: reproduces all output files (one process, about 3 minutes on an idle core). Units of the slope variable u: 2^-34.
set -e
gcc -O3 -march=native -w -o /tmp/n038_window window.c -lm
gcc -O3 -march=native -w -o /tmp/n038_ordinary ordinary.c -lm
/tmp/n038_ordinary 17179869184 22045261824 7 1154500 > out_ordinary_1.txt                 # 1 <= u <= 1.283203125
/tmp/n038_window 2 22045261824 22129147904 3 8 3 4 0.99 > out_window_t34_Q3.txt            # window at t = 3/4, Q = r = 3
/tmp/n038_ordinary 22129147904 25702694912 7 1154500 > out_ordinary_2.txt                 # 1.2880859375 <= u <= 1.49609375
/tmp/n038_window 1 25702694912 25769803776 4 8 4 5 0.998 262144 > out_window_t1_Q4.txt     # window at t = 1, Q = r = 4
# cross-check of the window at t = 1 with other exponents, Q = r = 3 (the last piece needs a finer mesh)
/tmp/n038_window 1 25702694912 25769541632 3 8 4 5 0.995 4194304 > out_window_t1_Q3.txt
/tmp/n038_window 1 25769541632 25769803776 3 9 4 5 0.995 262144 >> out_window_t1_Q3.txt
python3 final_check.py
