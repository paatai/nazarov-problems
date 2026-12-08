#!/bin/sh
# Recheck of Table 1 and the examples of Section 9.2 with longest.c.
# Usage: sh table1.sh > table1.out
set -e
B=${TMPDIR:-/tmp}/sawaud1_longest_bin
cc -O2 -o "$B" "$(dirname "$0")/longest.c"
for src in "5 5 0 0" "5 5 2 2" "6 6 0 0" "6 6 2 2"; do
  $B $src
  for h in 1 2 3; do $B $src -min $h; done
done
$B 7 7 0 0
$B 7 7 0 0 1 1
$B 7 7 0 0 -min 1
echo "# examples of Section 9.2"
$B 5 5 0 0 2 0 1 4
$B 6 6 0 0 2 0 2 3 5 4
$B 6 6 2 2 0 2 5 2 1 0
echo "# ladders {0,...,L-1} x {0,1}, source (0,0), no holes"
for L in 4 8 12; do $B $L 2 0 0; done
