"""n=3: scan V(lam;x0)/T_2(x0) over a grid of frequency configurations lam=(0,a,b), 0<a<b (evidence only).
Usage: python3 grid_n3.py x0
"""
import sys
import numpy as np
from extremal import V, cheb

x0 = float(sys.argv[1])
T = cheb(2, x0)
best = (-1, None)
worst_excess = -np.inf
for b in np.geomspace(0.05, 30, 22):
    for frac in np.linspace(0.02, 0.98, 13):
        a = frac * b
        vg, vl, _ = V([0.0, a, b], x0, M=400, Mfine=6000)
        worst_excess = max(worst_excess, vl / T)
        if vl / T > best[0]:
            best = (vl / T, (a, b), vg / T)
print(f"x0={x0}: max over grid of Vlow/T = {best[0]:.6f} at (a,b)={best[1]}, grid-UB/T there = {best[2]:.6f}")
