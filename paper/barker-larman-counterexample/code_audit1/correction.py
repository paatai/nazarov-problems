# Curated by Paata Ivanisvili
# Audit 1: the correction of Section 7 (formula (7.2)) with the exact map, for general (N,p).
# The cut-off is chi(x) = B(x) - B(x-1), B a smooth step on [-0.2,0.2]; so sum chi(x+n) = 1.
from mpmath import mp, mpf, exp, log, pi, sin, cos


def B(x):
    if x <= mpf('-0.2'):
        return mpf(0)
    if x >= mpf('0.2'):
        return mpf(1)
    a, b = exp(-1 / (mpf('0.2') + x)), exp(-1 / (mpf('0.2') - x))
    return a / (a + b)


def chi(x):
    return B(x) - B(x - 1)


class Side:
    """One side of the fixed point: sign s, unperturbed phi_0, list of corrections b_j (functions of the time of type -s)."""

    def __init__(self, D, s):
        self.D, self.s = D, s
        self.corr = []                      # list of (left end, right end, function bhat')
        self.ymax = mpf(0)                  # phi = phi_0 for y >= ymax

    def omega(self, t):
        """b'(Y_{-s}(t)) = bhat'(t)/Y_{-s}'(t)"""
        for (l, r, f) in self.corr:
            if l < t < r:
                return f(t) / self.D.dY(-self.s, t)
        return mpf(0)

    def wt(self, t):
        """leaving curve \\tilde w at the point Y_{-s}(t)"""
        return self.D.W(-self.s, t) + self.omega(t)

    def Mt(self, t):
        """time (type -s) of \\tilde M(Y_{-s}(t)): solve Y(t') - gamma_{-s}(\\tilde w(t')) = Y(t)"""
        D, s = self.D, -self.s
        if not any(l - 2 < t < r + 1 for (l, r, f) in self.corr):
            return t + 1
        y = D.Y(s, t)
        F = lambda u: D.Y(s, u) - D.g(s, self.wt(u)) - y
        a, b = t + 1, t + 1 + mpf(10) ** (-mp.dps // 3)
        fa, fb = F(a), F(b)
        for _ in range(60):
            if fb == fa:
                break
            c = b - fb * (b - a) / (fb - fa)
            a, fa, b = b, fb, c
            if abs(b - a) < mpf(10) ** (-mp.dps + 8):
                break
            fb = F(b)
        return b

    def phi1_time(self, t):
        """phi_1 = phi - phi_0 at y = Y_{-s}(t), from (3.9): phi(y) = \\tilde w(\\tilde M(y)) - \\tilde w(y)"""
        if not any(l - 2 < t < r + 1 for (l, r, f) in self.corr):
            return mpf(0)
        return self.wt(self.Mt(t)) - self.wt(t) - self.D.phi0(self.D.Y(-self.s, t))

    def phi(self, y):
        v = self.D.phi0(y)
        if y < self.ymax:
            t = self.D.pos(-self.s, y)
            v += self.phi1_time(t)
        return v

    def step(self, y, q):
        q1 = q + self.phi(y)
        return y + self.D.g(self.s, q1), q1

    def coords(self, y, q):
        x = self.D.pos(self.s, y)
        return x, q - self.D.W(self.s, x)

    def add_correction(self, X, E, nq=240):
        """(7.2): E is a function on [X,X+3] (potential of the arriving curve)"""
        D, s = self.D, self.s
        lo, hi = X + mpf('0.8'), X + mpf('2.2')
        h = (hi - lo) / nq
        num = den = mpf(0)
        for i in range(1, nq):
            u = lo + i * h
            c = chi(u - X - 1) / D.alpha(s, u + 4)
            num += c * E(u)
            den += c
        cE = -num / den
        f = lambda t: chi(t - 5 - X - 1) * (E(t - 5) + cE) / D.alpha(s, t - 1)
        self.corr.append((lo + 5, hi + 5, f))
        self.ymax = max(self.ymax, D.Y(-s, lo + 3))
        return cE
