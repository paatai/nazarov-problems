"""Lateral points of steep wedges: is N(p, .) monotone there? (Context for Remark (1) after Corollary B.1.)
Usage: nice -n 10 python3 lateral_large_L.py > lateral_large_L.txt"""
import numpy as np
src = open("d1_wedge_check.py").read().split('print("check')[0]
exec(src)
for a in [1.0, 3.0, -1.0, -3.0]:
    theta = np.pi + 2 * np.arctan(a)
    out = []
    for rho in [0.05, 0.2, 0.5, 1.0, 2.0, 4.0]:
        out.append("rho/s=%.2f: %.4f" % (rho, worst_ratio(theta, 1.0, rho, trials=1500)))
    print("a = %5.2f theta = %.4f | max N(p,rho)/N(p,2rho): " % (a, theta) + "; ".join(out))
