#!/bin/bash
# Auditor 2: Table 1 and Section 9.2 recheck (independent enumerator table1.c)
cd "$(dirname "$0")"
{
./table1 box 5 5 0 0 1
./table1 box 5 5 2 2 1
./table1 box 5 5 0 0 2
./table1 box 5 5 2 2 2
./table1 box 6 6 0 0 1
./table1 box 6 6 2 2 1
echo "--- Section 9.2 examples"
./table1 one 5 5 0 0 2 0 1 4
./table1 one 6 6 0 0 2 0 2 3 5 4
./table1 one 6 6 2 2 0 2 5 2 1 0
for L in 4 8 12; do echo "ladder L=$L"; ./table1 one $L 2 0 0; done
./table1 box 6 6 0 0 2
./table1 box 6 6 2 2 2
./table1 box 7 7 0 0 0
./table1 one 7 7 0 0 1 1
} 2>&1 | tee run_table1.out
