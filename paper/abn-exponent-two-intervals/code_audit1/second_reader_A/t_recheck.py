# Curated by Paata Ivanisvili
"""Recheck of the negative values printed by t_adv.py (gaps ~1e-5): the same quantities with increasing quadrature resolution,
and an independent 40-digit computation (mpmath tanh-sinh, all differences formed from the exact input)."""
import numpy as np, mpmath as mp
import comb
from comb import Comb

def a2(D): return 2 * (D * (1 + D)) ** .5 / (1 + 2 * D)

def setres(nc, ng):
    comb.NC = nc
    comb._cosn = np.cos((np.arange(nc) + .5) * np.pi / nc)
    comb._gx, comb._gw = np.polynomial.legendre.leggauss(ng)

def vals(E, i0):
    E = np.array(E); C = Comb(E); s = C.L - 2 * C.h[i0]
    for j in range(i0 + 1, len(E)): s -= 2 * a2((E[j, 0] - E[j - 1, 1]) / C.L) * C.h[j]
    for j in range(i0 - 1, -1, -1): s -= 2 * a2((E[j + 1, 0] - E[j, 1]) / C.L) * C.h[j]
    sl = s / (C.L - (E[i0, 1] - E[i0, 0]))
    x = C.xi[-1]; vel = 1 / (C.kappa()[-1] * (E.reshape(-1) - x))
    r = np.sum(vel[1::2] - vel[0::2]) / (2 * a2((E[-1, 0] - E[-2, 1]) / C.L)) - 1
    sh = np.min((C.xi[:-1] - Comb(E[:-1]).xi) / (E[:-1, 1] - E[:-1, 0]))
    return sl, r, sh

# ---- 40 digit version
mp.mp.dps = 40
class MC:
    def __init__(self, E):
        self.a = [mp.mpf(repr(float(e[0]))) for e in E]; self.b = [mp.mpf(repr(float(e[1]))) for e in E]
        a, b = self.a, self.b; N = self.N = len(a); self.L = sum(b) - sum(a)
        # moments of prod_{l!=j}(x-c_l) with the weight |R|^{-1/2}; substitution x = a+(b-a) sin^2(th/2) near singularities handled by tanh-sinh on halves
        self.c = [(u + v) / 2 for u, v in zip(a, b)]
        A = mp.matrix(N, N); rhs = mp.matrix(N, 1)
        for i in range(N):
            for j in range(N):
                A[i, j] = self.integ(i, lambda x, j=j: mp.fprod(x - self.c[l] for l in range(N) if l != j), a[i], b[i])
            rhs[i] = -self.integ(i, lambda x: mp.fprod(x - self.c[l] for l in range(N)), a[i], b[i])
        d = mp.lu_solve(A, rhs)
        self.Q = lambda x: mp.fprod(x - c for c in self.c) + mp.fsum(d[j] * mp.fprod(x - self.c[l] for l in range(N) if l != j) for j in range(N))
        self.xi = []
        for i in range(N):
            lo, hi = a[i], b[i]; flo = self.Q(lo)
            for _ in range(130):
                m = (lo + hi) / 2; fm = self.Q(m)
                if (fm > 0) == (flo > 0): lo = m
                else: hi = m
            self.xi.append((lo + hi) / 2)
        self.h = [abs(self.integ(i, self.Q, a[i], self.xi[i])) for i in range(N)]
    def integ(self, i, f, lo, hi):
        """int f |R|^{-1/2} over [lo,hi] in [a_i,b_i]; x-a_i = l sin^2(th), so x-a_i and b_i-x are exact products."""
        a, b = self.a, self.b; l = b[i] - a[i]
        def g(th):
            s, c = mp.sin(th), mp.cos(th)
            u, v = l * s * s, l * c * c            # x-a_i, b_i-x
            x = a[i] + u
            r = mp.mpf(1)
            for j in range(self.N):
                if j < i: r *= (u + (a[i] - a[j])) * (u + (a[i] - b[j]))
                if j > i: r *= (v + (a[j] - b[i])) * (v + (b[j] - b[i]))
            return 2 * f(x) / mp.sqrt(r)
        t = lambda x: mp.asin(mp.sqrt((x - a[i]) / l))
        T0, T1 = t(lo), t(hi)
        pts = [T0] + [p for p in (mp.mpf('1e-3'), mp.mpf('.02'), mp.mpf('.3'), mp.pi / 4, mp.pi / 2 - mp.mpf('.3'), mp.pi / 2 - mp.mpf('.02'), mp.pi / 2 - mp.mpf('1e-3')) if T0 < p < T1] + [T1]
        return mp.quad(g, pts)

def mvals(E, i0):
    C = MC(E); a, b, N = C.a, C.b, C.N
    A = lambda D: 2 * mp.sqrt(D * (1 + D)) / (1 + 2 * D)
    s = C.L - 2 * C.h[i0]
    for j in range(i0 + 1, N): s -= 2 * A((a[j] - b[j - 1]) / C.L) * C.h[j]
    for j in range(i0 - 1, -1, -1): s -= 2 * A((a[j + 1] - b[j]) / C.L) * C.h[j]
    sl = s / (C.L - (b[i0] - a[i0]))
    x = C.xi[-1]
    kap = mp.fprod(x - t for t in C.xi[:-1]) / mp.sqrt(mp.fprod(abs((x - a[j]) * (x - b[j])) for j in range(N)))
    dL = mp.fsum(1 / (kap * (b[j] - x)) - 1 / (kap * (a[j] - x)) for j in range(N))
    r = dL / (2 * A((a[-1] - b[-2]) / C.L)) - 1
    M = MC(E[:-1])
    sh = min((C.xi[j] - M.xi[j]) / (b[j] - a[j]) for j in range(N - 1))
    return mp.nstr(sl, 12), mp.nstr(r, 12), mp.nstr(sh, 12)

cases = [([[0.0, 2e-05], [0.99998, 1.0], [1.00002, 1.99998]], 2),
         ([[0.0, 2e-05], [3e-05, 0.99998], [1.99994, 1.99995], [2.9999, 2.99992]], 1),
         ([[0.0, 2e-05], [3e-05, 0.99972], [0.99974, 0.99999], [1.99968, 1.99972]], 2),
         ([[0.0, 0.99997], [0.99998, 1.0], [1.99997, 1.99998]], 2),
         ([[0.0, 0.99962], [0.99963, 0.99989], [0.9999, 0.99992], [0.99993, 0.99995], [1.99957, 1.99966]], 3),
         ([[0.0, 0.64656], [4638.28623, 4638.35973], [9275.9994, 9276.27934]], 2),
         ([[0.0, 0.50342], [1.74443, 2.24097], [2.33772, 2.33774], [2.35193, 2.35195]], 0),
         ([[0.0, 2e-05], [0.94758, 1.89514], [1.89522, 1.89523], [2.0589, 2.11023], [3.05779, 3.05887]], 0)]
if __name__ == "__main__":
    for E, i0 in cases:
        print("E =", E, "i0 =", i0)
        for nc, ng in ((200, 80), (3000, 600)):
            setres(nc, ng)
            try:
                v = vals(E, i0)
                print("   double, nodes %5d/%4d: slack4.8 %.6g   ratio4.7-1 %.6g   shift4.5 %.6g" % ((nc, ng) + v), flush=True)
            except Exception as ex:
                print("   double, nodes", nc, ng, "failed:", type(ex).__name__, flush=True)
        print("   40 digits              : slack4.8 %s   ratio4.7-1 %s   shift4.5 %s" % mvals(E, i0), flush=True)
