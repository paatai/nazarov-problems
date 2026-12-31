# Curated by Paata Ivanisvili
"""Compares formula (2.2) for h with the output file of grid_general.c (a lower bound of h from an independent monotone iteration).
usage: ./grid_general Q N B K iterations out.bin ; python3 compare_general.py Q out.bin"""
import sys
import numpy as np
from check_general import Table

Q = float(sys.argv[1]); f = open(sys.argv[2], 'rb'); N, K = np.fromfile(f, dtype=np.int32, count=2); Q1, B, st = np.fromfile(f, dtype=np.float64, count=3)
hg = np.fromfile(f, dtype=np.float64, count=(N+1)**2).reshape(N+1, N+1); T = Table(Q, 300); c = T.c; d = []
print("Q=%g: grid N=%d (mesh %.3f), %d levels; C*(Q)=%.4f" % (Q, N, st, K, c))
for b in np.linspace(0.1*c, 0.97*c, 9):
    j = int(round(b/st)); rk, Sk, hk = T.lines(j*st)
    for th in (0.3, 0.7, 1.0):
        i = int(round(th*b/st)); i = min(i, j); v = float(np.interp(i*st, rk, hk)); d.append(v-hg[i, j]); print("  a=%.3f b=%.3f  formula %.5f  grid %.5f  difference %.1e" % (i*st, j*st, v, hg[i, j], d[-1]))
print("  differences between %.1e and %.1e (formula minus grid; the grid value is a lower bound)" % (min(d), max(d)))
