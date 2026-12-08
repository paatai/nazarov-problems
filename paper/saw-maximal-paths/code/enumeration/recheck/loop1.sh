#!/bin/bash
# usage: loop1.sh m sx sy (all single holes); needs ./indep_enum (gcc -O2 -o indep_enum indep_enum.c)
cd "$(dirname "$0")"
m=$1; sx=$2; sy=$3
best=999999999
for ((y=0;y<m;y++)); do for ((x=0;x<m;x++)); do if [ "$x $y" != "$sx $sy" ]; then
  r=$(./indep_enum $m $sx $sy $x $y); N=$(echo "$r" | sed -E 's/.*N_Lmax=([0-9]+).*/\1/')
  if [ $N -lt $best ]; then best=$N; bl="$r hole: $x $y"; fi
fi; done; done
echo "m=$m src=($sx,$sy) h=1: min N_Lmax=$best ($bl)"
