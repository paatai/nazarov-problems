# Normalized explicit bounds for large r (see squeeze_core.py): both must tend to -2/3 for 1<a<2.
import sys
import numpy as np
from squeeze_core import rel_logb2, ub, lbd

print("target -2/3 = -0.6667; entries: lower bound / upper bound for log P/(d^3 r^{3a-2})")
for a, rs in [(1.2, [100, 1000, 10000, 100000]), (4 / 3, [100, 1000, 10000, 60000]), (1.5, [30, 100, 1000, 10000]), (1.8, [30, 100, 300, 1000])]:
    for d in [1.0, 2.0]:
        for sgn in [1, -1]:
            row = []
            for r in rs:
                R = r * r
                X = d * r**a
                N = int(np.floor(R + X)) + 1 if sgn > 0 else int(np.ceil(R - X)) - 1
                if N < 0:
                    row.append("      --       ")
                    continue
                W = int(3 * X + 60 * r)
                k, lb = rel_logb2(R, W)
                nrm = d**3 * r ** (3 * a - 2)
                row.append("%7.3f/%7.3f" % (lbd(R, N, k, lb) / nrm, ub(R, N, lb) / nrm))
            print("a=%.3f d=%.0f sign=%+d r=%s :  %s" % (a, d, sgn, rs, "  ".join(row)))
            sys.stdout.flush()
