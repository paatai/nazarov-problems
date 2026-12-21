"""Confirmation of constructor_B v2: the O(L^2) upper bound of the Remark in its Section 4.

Strategy: in ring i the switching points sit at the offsets 0 = o_0 < o_1 < ... < o_z = N_i - 1, where the gaps are the
Zeckendorf parts of N_i - 1 (z = z(N_i - 1) = floor(m_i / 2)); the last point of ring i switches to the first point of
ring i+1, or to y_q.  Claimed: log I_1(y^(L)) <= log R_strategy <= sum_i (floor(m_i/2) log C_0 + log 4), with
C_0 = sup_k P_{F'_k}(alpha) < infinity (P_{F'_k}(alpha) converges, Mestel-Verschueren).
Usage: python3 v2_upper_bound_check.py [Lmax]   (default 8; the exact dynamic program is run for L <= 8)
"""
import math
import sys
from common import PF, zeck, configuration, log_sudler_table, log_itau_blockdp, log_R


def zeck_parts(n):
    fs = [1, 2]
    while fs[-1] <= n:
        fs.append(fs[-1] + fs[-2])
    parts = []
    for f in reversed(fs):
        if f <= n:
            parts.append(f)
            n -= f
    return parts


if __name__ == "__main__":
    Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    kmax = 30
    logP = log_sudler_table(PF(kmax))
    vals = [math.exp(logP[PF(k)]) for k in range(1, kmax + 1)]
    C0 = max(vals)
    print("P_{F'_k}(alpha), k = 1..%d: max %.6f at k = %d; last values %s"
          % (kmax, C0, 1 + vals.index(C0), ", ".join("%.6f" % v for v in vals[-4:])))
    print(" L |   q   | exact log I_1 | log R(strategy) | bound sum(floor(m_i/2) log C0 + log 4) | z(N_i-1) = floor(m_i/2)")
    for L in range(1, Lmax + 1):
        y, ms, Ns, blocks = configuration(L)
        q = len(y) - 1
        n = [0]
        for (start, stop), N in zip(blocks, Ns):
            o = 0
            n.append(start)
            for part in zeck_parts(N - 1):
                o += part
                n.append(start + o)
            assert n[-1] == stop - 1
        n.append(q)
        lr = log_R(y, n)
        bound = sum((m // 2) * math.log(C0) + math.log(4) for m in ms)
        zok = all(zeck(N - 1) == m // 2 for N, m in zip(Ns, ms))
        exact = log_itau_blockdp(y) if L <= 8 else float("nan")
        print("%2d | %5d | %13.4f | %15.4f | %38.4f | %s" % (L, q, exact, lr, bound, zok))
