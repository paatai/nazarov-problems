# Curated by Paata Ivanisvili
"""Independent sanity checks of the certificates (not part of the proof).
(1) exact: B(P,Q,R)+B(P,R,Q)+B(Q,R,P) = p_s(P,Q,R) at random rational triangles;
(2) exact evaluation of |B| / (M^{-s-1} m^{1-s}) along degenerating rational triangles (must stay bounded);
(3) floating point: b_l(tau) by direct quadrature of the kernel k(u,t), compared with the polynomial formula of Section 7."""
import sys, os, json, glob, random, math
from fractions import Fraction as F
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
def load(fn):
    S = json.load(open(fn)); return S, [tuple(f) for f in S['forms']], [F(x) for x in S['c']]
def B(fs, c, P, Q, R):
    pw = {}
    def p(x, e):
        if (x, e) not in pw: pw[(x, e)] = x ** e
        return pw[(x, e)]
    return sum((x * (p(P, al) * p(Q, be) + p(P, be) * p(Q, al)) * p(R, ga) for (al, be, ga), x in zip(fs, c) if x != 0), F(0)) / 2
def ps(s, P, Q, R):
    a = (s + 1) // 2; k = lambda A, B_, C: F(1, 2) * (A + B_ - C) / (A * B_) ** a
    return k(P, Q, R) + k(P, R, Q) + k(Q, R, P)
def dist2(x, y): return (x[0] - y[0]) ** 2 + (x[1] - y[1]) ** 2
def rnd(): return (F(random.randint(-9, 9), random.randint(1, 5)), F(random.randint(-9, 9), random.randint(1, 5)))
def cyclic(S, fs, c, n=5):
    k = 0
    while k < n:
        x, y, z = rnd(), rnd(), rnd(); P, Q, R = dist2(x, y), dist2(x, z), dist2(y, z)
        if 0 in (P, Q, R): continue
        if B(fs, c, P, Q, R) + B(fs, c, P, R, Q) + B(fs, c, Q, R, P) != ps(S['s'], P, Q, R): return False
        k += 1
    return True
def a2(S, fs, c):
    s = S['s']; out = []
    for which in range(2):                      # 0: x,y close (P small), 1: y,z close (R small)
        row = []
        for k in (1, 2, 3, 4, 5):
            best = 0.0
            for (cx, cy) in ((1, 0), (F(3, 5), F(4, 5)), (F(-5, 13), F(12, 13)), (0, 1)):
                m = F(1, 10 ** k); p0 = (F(0), F(0)); p1 = (m * cx, m * cy); p2 = (F(1), F(0))
                x, y, z = (p0, p1, p2) if which == 0 else (p2, p0, p1)
                P, Q, R = dist2(x, y), dist2(x, z), dist2(y, z); M2, m2 = max(P, Q, R), min(P, Q, R)
                best = max(best, abs(float(B(fs, c, P, Q, R) * M2 ** ((s + 1) // 2) * m2 ** ((s - 1) // 2))))
            row.append(round(best, 4))
        out.append(row)
    return out
def quadrature(S, fs, c, d, l, tau, cut=0.02):
    from scipy.special import eval_gegenbauer, gamma
    s = S['s']; nu = (d - 2) / 2; gx, gw = np.polynomial.legendre.leggauss(16)
    def pan(e): a, b = e[:-1, None], e[1:, None]; return ((b - a) / 2 * gx + (a + b) / 2).ravel(), ((b - a) / 2 * gw).ravel()
    cf = [float(x) for x in c]
    def Bf(P, Q, R): return sum(x * .5 * (P ** float(al) * Q ** float(be) + P ** float(be) * Q ** float(al)) * R ** float(ga) for (al, be, ga), x in zip(fs, cf) if x)
    def part(u, wu, v, wv):
        t = 1 - v * v; W = wv * 2 * v * (v * v * (2 - v * v)) ** ((d - 3) / 2) * eval_gegenbauer(l, nu, t) / eval_gegenbauer(l, nu, 1.0)
        U = u[:, None]; K = Bf(np.exp(U), np.exp(-U), 4 * np.sinh(U / 2) ** 2 + 2 * v * v); return (wu * np.cos(u * tau) * (K * W).sum(axis=1)).sum()
    u0, wu0 = pan(np.linspace(0, cut, 3)); u1, wu1 = pan(np.concatenate([np.geomspace(cut, 2, 30), np.linspace(2, 12, 40)[1:]]))
    v0, wv0 = pan(np.linspace(0, cut, 3)); v1, wv1 = pan(np.geomspace(cut, math.sqrt(2), 40))
    I = part(u1, wu1, v0, wv0) + part(u1, wu1, v1, wv1) + part(u0, wu0, v1, wv1)     # only u,v < cut is omitted
    return 2 * I * 2 * math.pi ** ((d - 1) / 2) / gamma((d - 1) / 2) / (2 * math.pi)
def formula(S, fs, c, d, l, tau):
    import mpmath as mp
    s = S['s']; L = mp.mpf(l + s) / 2; D = mp.mpf(l + d - s) / 2; t = mp.mpf(tau) / 2; phi = lambda e: mp.gamma(L + e + 1j * t) / mp.gamma(D - e - 1j * t); mp.mp.dps = 50
    return float(mp.pi ** (mp.mpf(d) / 2) / (2 * mp.pi) * sum(mp.mpf(x.numerator) / x.denominator * mp.gamma(mp.mpf(d) / 2 + ga) / mp.gamma(-ga) * mp.re(phi(al) * mp.conj(phi(be))) for (al, be, ga), x in zip(fs, c) if ga < 0 and x))
if __name__ == "__main__":
    random.seed(5)
    for fn in sys.argv[1:] or sorted(glob.glob(os.path.join(here, "certificates", "*.json"))):
        S, fs, c = load(fn); print(os.path.basename(fn), "| cyclic sum exact:", cyclic(S, fs, c), "| (A2) ratios, m = 10^-1..10^-5:", a2(S, fs, c), flush=True)
        if S['s'] <= 5:
            d = S.get('d0', S.get('d'))
            for l in (0, 1, 2, 5):
                for tau in (0.8, 3.0): print(f"    d={d} l={l} tau={tau}: quadrature {quadrature(S, fs, c, d, l, tau):.7f}  formula {formula(S, fs, c, d, l, tau):.7f}", flush=True)
