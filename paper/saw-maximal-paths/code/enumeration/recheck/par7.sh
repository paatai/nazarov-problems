#!/bin/bash
# 7x7 box, source (0,0), all single holes, unpruned DFS, 7 parallel jobs
# needs ./indep_enum (gcc -O2 -o indep_enum indep_enum.c)
cd "$(dirname "$0")"
for y in 0 1 2 3 4 5 6; do for x in 0 1 2 3 4 5 6; do
  if [ "$x $y" != "0 0" ]; then echo "$x $y"; fi
done; done | xargs -P 7 -L 1 bash -c './indep_enum 7 0 0 $0 $1 | sed "s/$/ hole: $0 $1/"' > seven_h1_c.txt
echo finished > seven_h1_c.done
