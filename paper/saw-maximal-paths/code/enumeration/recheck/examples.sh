#!/bin/bash
# Column h=0 of Table 1 and the forcing examples of the text; needs ./indep_enum (gcc -O2 -o indep_enum indep_enum.c)
cd "$(dirname "$0")"
./indep_enum 5 0 0
./indep_enum 5 2 2
./indep_enum 6 0 0
./indep_enum 6 2 2
./indep_enum 7 0 0
./indep_enum 5 0 0 2 0 1 4
./indep_enum 5 0 0 2 4 1 3 1 0
./indep_enum 5 2 2 1 2 0 0 2 0
./indep_enum 6 0 0 2 0 2 3 5 4
./indep_enum 6 2 2 0 2 5 2 1 0
