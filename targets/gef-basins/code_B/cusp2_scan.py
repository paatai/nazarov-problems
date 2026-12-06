import sys
import numpy as np
from cusp2 import check
for c in [2.01, 2.03, 2.05, 2.07, 2.09]:
    for b in [0.13, 0.16, 0.2, 0.25, 0.3]:
        res = check(c, b, verbose=(c == 2.05 and b == 0.2))
        txt = "; ".join("s=%s |w|=%.3f U=%.4f -> %s" % (np.round(s, 4), w, u, e) for s, w, u, e in res)
        print("c=%.2f b=%.2f  %s" % (c, b, txt), flush=True)
