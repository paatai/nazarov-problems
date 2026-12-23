#!/bin/bash
# gcc -O2 -o /tmp/aud069/skel skel.c -lm
for m in 0 1 2 3; do for n in 3 4 5 6 8 12; do s=6000; [ $n -ge 6 ] && s=2500; [ $n -ge 12 ] && s=1000; /tmp/aud069/skel $n $s $((100*m+n)) $m; done; done
