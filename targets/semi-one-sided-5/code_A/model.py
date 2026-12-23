# Curated by Paata Ivanisvili
# Exact cost of a head K for an outer function delta = exp(-2 sum_{q>=1} mu^(q) z^q), delta(0) = 1, where mu is a positive measure on the circle:
# atoms (list of (mass, position)) or l*chi_E dm (list of arcs (a, b) of E and the depth l).
# cost(K) = min{ |v| : v in H^2, v(0) = 1, (delta v)^(k) = 0 for k in K } = 1/dist(e_0, span{C_k : k in K}), C_k = sum_m conj(delta_{k-m}) z^m.
# All arithmetic in balls (python-flint); prec is set by the caller.
from flint import acb, arb, acb_series, ctx
import math

def sq(x):                                          # |x|^2 without pow(): in python-flint a ball around 0 raised to ** 2 gives nan
    return x.real * x.real + x.imag * x.imag if hasattr(x, 'imag') else x * x

def log_coeffs(Q, atoms=(), arcs=(), depth=0.0):
    # s_q = -2 mu^(q), q = 1..Q
    pi = arb.pi(); s = [acb(0)] * (Q + 1)
    at = [(arb(m), arb(x)) for m, x in atoms]; ar = [(arb(a), arb(b)) for a, b in arcs]; L = arb(depth)
    for q in range(1, Q + 1):
        t = acb(0)
        for m, x in at: t += m * (acb(0, -2 * q) * pi * x).exp()
        for a, b in ar: t += L * ((acb(0, -2 * q) * pi * a).exp() - (acb(0, -2 * q) * pi * b).exp()) / (acb(0, 2 * q) * pi)
        s[q] = -2 * t
    return s

def delta_from_log(s, Q):
    old = ctx.cap; ctx.cap = max(old, Q + 1)
    e = acb_series(s, Q + 1).exp(); d = [e[i] for i in range(Q + 1)]; ctx.cap = old
    return d

def gram(d, Q):
    # G[k][l] = sum_{r=0}^{k-1} d_r conj(d_{r+l-k}) for 1 <= k <= l <= Q (stored for k <= l)
    G = [None] * (Q + 1)
    for k in range(1, Q + 1): G[k] = [None] * (Q + 1)
    cd = [x.conjugate() for x in d]
    for diff in range(0, Q):
        t = acb(0)
        for r in range(0, Q - diff):
            t += d[r] * cd[r + diff]
            k = r + 1
            G[k][k + diff] = t
    return G

def entry(G, k, l):
    return G[k][l] if k <= l else G[l][k].conjugate()

def mid(z):                                          # keep midpoints only: exploration, 2^-prec accuracy without ball blow-up
    return acb(z.real.mid(), z.imag.mid())

class Head:
    # incremental cost of a growing head
    def __init__(self, d, G):
        self.d, self.G, self.K, self.inv, self.c2 = d, G, [], [], acb(1)
    def _g(self, k):
        return [entry(self.G, i, k) for i in self.K]
    def gain(self, k):
        # new cost^2 if k is added
        g = self._g(k); n = len(self.K)
        x = [sum((self.inv[i][j] * g[j] for j in range(n)), acb(0)) for i in range(n)]
        num = self.d[k] - sum((g[i].conjugate() * self._y[i] for i in range(n)), acb(0)) if n else self.d[k]
        den = entry(self.G, k, k) - sum((g[i].conjugate() * x[i] for i in range(n)), acb(0))
        return self.c2.real + sq(num) / den.real, x, g, den, num
    def add(self, k):
        c2, x, g, den, num = self.gain(k); n = len(self.K); s = 1 / den
        inv = [[self.inv[i][j] + x[i] * x[j].conjugate() * s for j in range(n)] + [-x[i] * s] for i in range(n)]
        inv.append([-x[j].conjugate() * s for j in range(n)] + [s])
        self.K.append(k); self.inv = [[mid(z) for z in row] for row in inv]; self.c2 = acb(mid(acb(c2)))
        self._y = [mid(sum((self.inv[i][j] * self.d[self.K[j]] for j in range(n + 1)), acb(0))) for i in range(n + 1)]
        return self.logcost()
    def logcost(self):
        return 0.5 * math.log(float(self.c2.real))
    _y = []

def cost_of(d, G, K):
    H = Head(d, G)
    for k in K: H.add(k)
    return H.logcost()

def logP(d, x=None):
    x = len(d) - 1 if x is None else x
    return 0.5 * math.log(float(sum((sq(d[q]) for q in range(x + 1)), arb(0))))
