#!/bin/bash
# Second batch (larger n), as actually run. Bern(1/2) at n = 70 was dropped: its first sample did not finish in 6 minutes.
# Bern(0.2) at n = 40 was stopped after 3 samples (about 2 minutes per sample).
cd "$(dirname "$0")"
job() { timeout "$4" /tmp/saw_max "$1" "$2" "$((1000 + $1))" "$3" > "out_law$3_n$1.txt"; }
job 40 20 4 1500
job 60 20 3 600
job 40 12 1 1500
