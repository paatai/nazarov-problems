"""Hostile audit B: exact log I_1 of the rings for given L (block DP, exact phases), plus the reduction bound.
Usage: python3 large_L.py 10 11      (L = 11 has q = 166761 and takes several minutes)
"""
import sys
import math
import time
from common import configuration, log_itau_blockdp, log_sudler_table, log_f_table, log_g

if __name__ == "__main__":
    for L in [int(a) for a in sys.argv[1:]] or [10]:
        t0 = time.time()
        y, ms, Ns, blocks = configuration(L)
        v = log_itau_blockdp(y)
        t1 = time.time()
        lb = float("nan")
        if max(Ns) <= 200000:
            logP = log_sudler_table(max(Ns))
            lf = log_f_table(max(Ns), logP)
            lb = -L * math.log(3.0) + sum(log_g(N, lf) for N in Ns)
        print("L=%2d q=%7d D/Delta=3^L=%d exact log I_1=%.4f logI_1/L^2=%.4f logI_1/log(D/Delta)=%.4f "
              "reduction LB=%.4f  (DP %.0fs)" % (L, len(y) - 1, 3 ** L, v, v / L ** 2, v / (L * math.log(3)), lb,
                                                t1 - t0), flush=True)
