# Curated by Paata Ivanisvili
"""Second verification of region_n6.json: Proposition 6.3 of the paper for n = 6, 1 <= lambda <= 1.003.  Only the multipliers and the parameters
(x0, eps, eps', c, c', C', gamma) are read; all bounds are computed again with the interval arithmetic of verify_n6.py (no code of region6.cpp and of the search programs)."""
import json, math, sys
sys.dont_write_bytecode = True
import numpy as np, mpmath as mp
from verify_n6 import *

rec = json.load(open("region_n6.json")); g = rec["region"]; la, lb = rec["cell"][0], rec["cell"][1]; assert la == 1.0
q = Cell(la, lb, 1.0, 9.0, 1e-9); assert q.r1 == q.r                                                   # no effective inradius here
x0, s, sj, cc, cq, kp, C, (g1, g2) = g["x0"], g["s"], g["sj"], g["c"], g["cq"], g["kappa"], g["C"], g["g"]; zero = {}; Q0, y0 = x0 ** 8 - 1, x0 ** 5 - 1; H = q.H
# the order of the moment functions is the same as in (5.3); "N1" etc. are multipliers [m0, m1, eta]
ct = lambda z: [z[1], z[2]]
N1 = min(1 + q.upper(ct(rec["N1"]), {n: mp.mpf(1), 0: mp.mpf(-1)}), q.Nb); b = q.upper(ct(rec["b"]), zero, lin=-1.0)
def far(z, poly, q0):                                                                                  # E (poly - q0)_+ or sigma{x > x0}
    P = q.comb(ct(z)); e1 = [q.r, x0]; e2 = [x0, q.R]; f = lambda P: (lambda X, C: (sum((C.pw(k) * iv(v) for k, v in P.items()), I(np.zeros_like(X.a))), sum((X.pw(k - 1) * iv(v * k) for k, v in P.items() if k), I(np.zeros_like(X.a)))))
    return max(-lowest(f(P), e1, 1e-9), -lowest(f(addp(P, poly, -1)), e2, 1e-9)) - 0.0 if q0 is None else max(-lowest(f(P), e1, 1e-9), -lowest(f(addp(addp(P, poly, -1), {0: mp.mpf(q0)})), e2, 1e-9))
BQ, By, Bs = far(rec["far"][0], {8: mp.mpf(1), 0: mp.mpf(-1)}, Q0), far(rec["far"][1], {5: mp.mpf(1), 0: mp.mpf(-1)}, y0), far(rec["far"][2], {0: mp.mpf(1)}, None)
cqm = mp.mpf(cq); e = cqm - 1; W = NU2 - NU4; U = {10: NU4 + W, 5: -2 * NU4 + 2 * W * e, 0: NU4 + W * e * e, 16: W * cqm ** 2, 8: -2 * W * cqm * e, 13: -2 * W * cqm}
v = q.upper(ct(rec["v"]), U, tol=1e-9); T = C * v; L = mp.mpf(5) / 6 * mp.log(N1) + T; th = lo(L / (mp.exp(L) - 1)); w0i = q.om(I(np.array([x0]))); w0 = I(w0i.a[0], w0i.b[0]); d1 = hi(mp.sqrt(mp.mpf(q.r) / (1 + q.r)) / 5); b1_ = hi(b + d1 * By)
# Faber-Krahn, kernel
be = mp.findroot(lambda t: (12 * t - 8 * mp.sin(2 * t) + mp.sin(4 * t)) / (12 * mp.pi) - Bs * (1 + mp.mpf(10) ** -9), .4); Lam = lo((mp.mpf("4.4934") / be) ** 2 - mp.mpf(10) / 3); cn = 9 * mp.pi / 32
kf = hi(min(cn * (By / mp.sin(t) + 2 * (mp.mpf(q.R) ** 5 - 1 - y0) * (mp.quad(lambda z: mp.sin(z) ** 3, [0, t]) - mp.quad(lambda z: mp.sin(z) ** 4, [0, t]) / mp.sin(t)) / (3 * mp.pi / 8)) for t in mp.linspace(.1, 1.5, 57)) * (1 + mp.mpf(10) ** -9)); c0 = hi(mp.root(q.Nb, 6)); k1 = (1 + 1 / s) * D2 * BQ
# (6.2): Gamma(a, max(H^(a), x)) <= C (a-1)^2 - gamma(x) for x <= 1.9 (x = rho/N^{1/n} <= R < 1.9)
smax = hi(mp.sqrt(lb)); kh = lo(mp.sqrt(mp.mpf(1) / 8) / c0); ahi, alo = hi(MN * min(1, N1)), lo(YN / smax); ed = np.unique(np.r_[np.linspace(alo, ahi, 80001), np.linspace(.93, 1.07, 14001), 1.0]); a1, a2 = ed[:-1], ed[1:]; Hh = kh * chi(a1 * (1 - 1e-12)) * (1 - 1e-12); Gq = sum(j * a2 ** (j - 1) for j in range(1, 7)) / 6 * (1 + 1e-13); dm = np.where((a1 <= 1) & (a2 >= 1), 0, np.minimum((a1 - 1) ** 2, (a2 - 1) ** 2))
def slack(x):
    z = np.maximum(Hh, x); big = z * a1 > 1 + 1e-12; E = np.where(z >= 1, a1 ** 7, a2 ** 7) * (1 - z) + (1 - z ** -6.) / 6; s2 = (C - Gq) * dm; return np.where(big, np.maximum(C * dm - E, np.where(C > Gq, s2, -9)), s2).min() + 1e-11
sm = lambda x: min(3.5 * (1 - 7 / (2 * C)) - 56 / 6 * x, (C - 3.5) / (1 + x) ** 2); xx = np.linspace(0, .02, 41); ok = slack(0.0) >= 0 and all(sm(b_) >= g1 / (1 + g2 * a_) for a_, b_ in zip(xx[:-1], xx[1:])); assert q.R < 1.9; xx = np.geomspace(.02, .9, 500); ok = ok and all(slack(1 + a_) >= g1 * b_ * b_ / (1 + g2 * b_) for a_, b_ in zip(xx[:-1], xx[1:])); print("inequality (6.2):", ok)
n2_, n4_ = float(NU2) * (1 + 1e-15), float(NU4) * (1 + 1e-15); G = lambda X: (lambda z: z * z * g1 * (z * g2 + 1.0).inv())(I(np.maximum((X * (1 / c0)).a - 1, 0), np.maximum((X * (1 / c0)).b - 1, 0)))
def F(X, far):
    w, y, Qx = q.om(X), X.pw(5) - 1.0, X.pw(8) - 1.0; vol = (X.pw(6) * 5.0 - X.pw(5) * 6.0 + 1.0) * I(DN(1 / 6), UP(1 / 6))
    if not far: z, z2 = w - Qx * cc, y - Qx * cq; f = (w.sq() * 32.0 - (y * d1 - w) * (32 * b1_) - z.sq() * (20 * (1 + s))) * th - (y.sq() * n4_ + z2.sq() * ((n2_ - n4_) * (1 + s))) * (C * (1 + sj))
    else: Qf, yf, z, z2, wf = Qx - Q0, y - y0, w0 - cc * Q0, I(y0 - cq * Q0), w - w0; f = (w0.sq() * 32.0 - (y * d1 - w0) * (32 * b1_) - z.sq() * (20 * (1 + s)) - Qf * (20 * k1 * cc * cc) + wf.sq() * Lam) * th - (I(y0 * y0) * n4_ + (z2.sq() * (1 + s) + Qf * (k1 * cq * cq)) * (n2_ - n4_)) * (C * (1 + sj)) - yf * (C * (1 + 1 / sj) * kf)
    return f - vol - (X - 1.0).sq() * kp + G(X)
def low(u, v, far):
    e = np.linspace(u, v, 4001); a, b = e[:-1], e[1:]
    for _ in range(40):
        bad = ~(F(I(a, b), far).a > 0)
        if not bad.any(): return True
        a, b = a[bad], b[bad]; c = .5 * (a + b); a, b = np.r_[a, c], np.r_[c, b]
        if len(a) > 2e6: return False
    return False
r1 = [low(q.r, .98, False), low(1.02, x0, False), low(x0, q.R, True)]
e = np.linspace(.98, 1.02, 401); X = I(e[:-1], e[1:]); w, dw = q.om(X), q.dom(X); ddw = X.sq() * (X * 2.0 + 3 * q.r) * q.r * .5 * ((X + q.r).sq()).inv() * dw.inv(); y, y1, y2 = X.pw(5) - 1., X.pw(4) * 5., X.pw(3) * 20.; q0, q1, q2 = X.pw(8) - 1., X.pw(7) * 8., X.pw(6) * 56.; S2 = lambda f, f1, f2: (f1.sq() + f * f2) * 2.0
D2F = (S2(w, dw, ddw) * 32.0 - (y2 * d1 - ddw) * (32 * b1_) - S2(w - q0 * cc, dw - q1 * cc, ddw - q2 * cc) * (20 * (1 + s))) * th - (S2(y, y1, y2) * n4_ + S2(y - q0 * cq, y1 - q1 * cq, y2 - q2 * cq) * ((n2_ - n4_) * (1 + s))) * (C * (1 + sj)) - (X.pw(4) * 150. - X.pw(3) * 120.) * I(DN(1 / 6), UP(1 / 6)) - 2 * kp
r1.append(bool((D2F.a > 0).all())); print("N1 %.6f b %.6f B_Q %.5f B_y %.5f B_sigma %.6f Lambda %.1f kappa_f %.5f theta %.5f; min F''/2 near 1: %.3f" % (N1, b, BQ, By, Bs, Lam, kf, th, D2F.a.min() / 2)); print("F >= (x-1)^2/4 on [%.4f, 0.98], [1.02, x0], [x0, %.4f] and F'' > 0 on [0.98, 1.02]:" % (q.r, q.R), r1, "ALL VERIFIED" if all(r1) and ok else "NOT VERIFIED")
