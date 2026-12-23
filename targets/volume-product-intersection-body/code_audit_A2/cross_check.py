"""Cross-check of the two programs (zonal.py: smooth meridians; check_nonsmooth.py: circumscribed polygonal meridians with M facets) on bodies of revolution
in R^3 far from the ball, among them the three maximizers of max_revolution.txt (log rho = sum c_k P_k)."""
import numpy as np
import re
from zonal import Zonal, legendre_n
import check_nonsmooth as cn
ks = [2, 4, 6, 8, 10, 12, 14]
B = [dict(zip(ks, [float(x) for x in m.split(',')])) for m in re.findall(r"c = \[(.*?)\]", open('max_revolution.txt').read())]
B += [{2: 0.02, 4: 0.1, 6: -0.02}, {2: 0.0, 4: -0.06, 6: 0.01}]
Z = Zonal(3, 200); P2 = legendre_n(3, 8)[2]
for c in B:
    a, b = Z.both(c)
    f, df, d2f = Z.functions(Z.poly(c)); out = []
    for M in (120, 240, 480):
        beta = (np.arange(M) + .5) / M * np.pi / 2
        lo, hi = beta - np.pi / 2, beta + np.pi / 2
        for _ in range(60):
            m = (lo + hi) / 2; up = m - np.arctan(df(m)) < beta; lo = np.where(up, m, lo); hi = np.where(up, hi, m)
        lh = f(lo) + np.log(np.cos(lo - beta))
        q = cn.quantities(3, beta, lh, P2, 3000, 2000, .7); out.append(q['DI'] / q['DK'])
    print(f"c = {list(c.values())}: D(K) = {a:.5f}, D(IK) = {b:.5f}, quotient {b/a:.4f}, convexity margin {Z.convex(c):.3f}; polygon program (M = 120, 240, 480): " + ", ".join(f"{x:.4f}" for x in out))
