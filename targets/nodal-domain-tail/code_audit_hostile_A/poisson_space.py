# Direct simulation of the Poisson exploration of Section 4 IN SPACE (positions and levels of A+,A-,B+,B- generated lazily),
# not through the one-step law (4.1).  Estimates P(D(1,L)): leaving (-L,L)^2 when started from level h=1.
import numpy as np
from math import log

rng = np.random.default_rng(11)


class Side:
    """one half-line t>=1 of a pair (minima process, maxima process); minima with level >= current threshold are generated lazily"""
    def __init__(self):
        self.pos, self.known, self.level = 1.0, 0.0, None  # level of the minimum at pos (None: no point there)

    def extend(self, thr):
        """move to the first minimum of level >= thr; return the largest maximum level found on the way"""
        best = 0.0
        while self.level is None or self.level < thr:
            # next minimum of level >= thr is at exponential distance of mean thr
            step = rng.exponential(thr)
            self.pos += step
            u = rng.random()  # largest maximum over a length step: P(<=x)=exp(-step/x)
            best = max(best, step / -np.log(u))
            self.level = thr / rng.random()  # Pareto(1) above thr
        return best


def run(h, Lmax):
    a, b = [Side(), Side()], [Side(), Side()]
    U = V = h
    su = sv = 0.0
    while True:
        new = max(s.extend(V) for s in a); sv = V
        U = max(U, new)
        r = max(s.pos for s in a + b)
        if r >= Lmax or (su == U and sv == V):
            return r
        new = max(s.extend(U) for s in b); su = U
        V = max(V, new)
        r = max(s.pos for s in a + b)
        if r >= Lmax or (su == U and sv == V):
            return r


n = 400000
R = np.array([run(1.0, 1e7) for _ in range(n)])
eta = 0.157764320676
print("L, P(leave (-L,L)^2 from level 1), P*L^eta, local slope")
prev = None
for L in [1e1, 1e2, 1e3, 1e4, 1e5, 1e6]:
    p = (R >= L).mean()
    s = "" if prev is None else "%.4f +- %.4f" % (log(prev[1] / p) / log(L / prev[0]), 2 * np.sqrt((1 - p) / (p * n) + (1 - prev[1]) / (prev[1] * n)) / log(10))
    print("%.0e  %.5f  %.4f  %s" % (L, p, p * L**eta, s))
    prev = (L, p)
print("eta = %.4f" % eta)
