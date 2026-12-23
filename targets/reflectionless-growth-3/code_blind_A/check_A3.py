"""Evidence only: the discretisation used in blind_reconstruction_A3.md.

Two atoms a_0 = a_1 = 1 at 0 and 1, then a mass structure S on (0, m) behind them; the mass axis is cut
into cells of length h, the S-intervals are kept as single cells.  The finite system with a linear
confining field is solved and normalised (positions 0 and 1 of the two atoms).  Printed: position of the
cell that contains the mass s (counted behind the two atoms), for h -> 0 and for growing total mass m.
The values must converge as h -> 0 and decrease in m (monotonicity in the number of atoms).
"""
import numpy as np

from check_A import solve1


def cells(m, h, S):
    ends = [0.0]
    pts = sorted(S)
    cur = 0.0
    out = []
    for (u, v) in pts + [(m, m)]:
        if u > cur:
            k = max(1, int(np.ceil((u - cur) / h - 1e-9)))
            out += [(u - cur) / k] * k
        if v > u:
            out.append(v - u)
        cur = max(cur, v)
    del ends
    return np.array(out)


def position(m, h, S, beta, svals):
    c = cells(m, h, S)
    w = np.concatenate([[1.0, 1.0], c])
    d, r = solve1(w, beta)
    x = np.concatenate([[0.0], np.cumsum(d)]) / d[0]
    e = np.cumsum(c)
    return [x[2 + np.searchsorted(e, s - 1e-12)] for s in svals], r


for beta in (0.3, 0.7):
    for S, name in (([], "S empty"), ([(1.0, 2.5)], "S = {(1,2.5]}")):
        svals = (0.5, 2.0, 3.0)
        print(f"beta={beta}, {name}; positions at s = {svals}")
        for m in (4.0, 8.0):
            for h in (0.5, 0.25, 0.125, 0.0625):
                p, r = position(m, h, S, beta, svals)
                print(f"   m={m}, h={h}: " + " ".join("%.5f" % v for v in p) + f"   residual {r:.0e}")
