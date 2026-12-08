#!/bin/bash
# usage: loop2.sh m sx sy (all pairs of holes); needs ./indep_enum (gcc -O2 -o indep_enum indep_enum.c)
cd "$(dirname "$0")"
m=$1; sx=$2; sy=$3
sites=()
for ((y=0;y<m;y++)); do for ((x=0;x<m;x++)); do if [ "$x $y" != "$sx $sy" ]; then sites+=("$x $y"); fi; done; done
best=999999999; cntone=0; skipped=0
n=${#sites[@]}
for ((i=0;i<n;i++)); do for ((j=i+1;j<n;j++)); do
  r=$(./indep_enum $m $sx $sy ${sites[$i]} ${sites[$j]})
  N=$(echo "$r" | sed -E 's/.*N_Lmax=([0-9]+).*/\1/'); L=$(echo "$r" | sed -E 's/.* Lmax=([0-9]+) .*/\1/')
  if [ $L -lt 8 ]; then skipped=$((skipped+1)); continue; fi
  if [ $N -eq 1 ]; then cntone=$((cntone+1)); fi
  if [ $N -lt $best ]; then best=$N; bl="$r holes: ${sites[$i]} / ${sites[$j]}"; fi
done; done
echo "m=$m src=($sx,$sy) h=2: min N_Lmax=$best ($bl); #patterns with N_Lmax=1: $cntone; skipped (Lmax<8): $skipped"
