# Curated by Paata Ivanisvili
"""Audit check of Theorem B: one-step inequality of B_1 for all kinds of admissible splittings, written from the statement (formulas (8), (9)),
independent of code_A.  Parameters are chosen by the rules (P0)-(P5), which are also tested.  Evaluation is done in the scaled variables
v = B_1/(Q m), so Q = 1e6 ... 1e200 is possible.  Reported: the largest value of  mean(B_1(V_+),B_1(V_-)) - B_1(V)  divided by Q m |f|-scale.
Also: mutation tests (theta below 4/(8-e); mu <= 0; b = 0; C_2 too small) must produce violations.
usage: python3 check_supersolution.py
"""
import math
import numpy as np

rng = np.random.default_rng(20261222)
TS = 4 / (8 - math.e)


class Par:
    def __init__(s, theta, thp, tau, om, e1, r, x0, eta, logQ, strict=True, C2=None, b=None):
        s.theta, s.thp, s.tau, s.om, s.e1, s.r, s.x0, s.eta, s.lQ = theta, thp, tau, om, e1, r, x0, eta, logQ
        s.c = e1 / 8; s.b = s.c * om / 4 if b is None else b; s.de = e1 / 2; s.M1 = (1 + e1) / s.de
        g = np.linspace(0, 1 + om, 200001)
        L = s.lp(g + tau) * thp
        s.shift = L.min()
        G = L - s.shift; dG = s.dlp(g + tau) * thp
        s.Gs = G.max(); s.G1 = np.abs(g * dG - G).max()
        g1 = np.linspace(0, 1, 20001)
        h = thp * s.lp(g1 + tau) - (1 + e1) * g1                 # bracket of (7) = h(sigma') - h(sigma)
        s.mu = theta * math.log(2) - (np.maximum.accumulate(h) - h).max()
        s.k1 = max(s.Gs, s.G1, 2 / om * (s.Gs * (1 / eta + 1.5) + 3 * (1 + 1 / eta)))
        need = max(2, 16 * s.M1, 8 * s.M1 / s.b if s.b else 0, 16 / r, 8 * s.Gs / r, 8 * (3 * s.Gs / r + 2 * s.M1 + 16 * s.M1 / (s.c * om)))
        s.C2 = need if C2 is None else C2
        s.k = theta * logQ + s.k1 + s.C2 + 2 / x0
        s.iQ = math.exp(-logQ)
        P = {"P0": 1 + om + tau < 2 * thp and (1 + e1) ** 2 * thp < theta, "P1": (1 + e1) ** 2 * thp <= (1 - r / 2) * (theta - 2 * s.M1 * x0),
             "P2": s.mu > 0, "P3": eta <= math.exp(-2) and r <= 1 and 3 * x0 <= 1 and s.iQ < x0 and
             s.Gs * (1.5 * eta + r / 2) + theta * eta * math.log(1 / eta) + s.M1 * x0 + 2 * eta + s.c * s.iQ <= s.mu, "P5": s.C2 >= need}
        s.P = P
        if strict:
            assert all(P.values()), P

    def lp(s, t):
        t = np.asarray(t, float)
        return np.where(t <= s.thp, np.log(np.maximum(t, 1e-300)) - t / s.thp, np.log(np.maximum(2 * s.thp - t, 1e-300)) + t / s.thp - 2)

    def dlp(s, t):
        return np.where(t <= s.thp, 1 / np.maximum(t, 1e-300) - 1 / s.thp, -1 / np.maximum(2 * s.thp - t, 1e-300) + 1 / s.thp)

    def G(s, sg):
        return s.thp * s.lp(sg + s.tau) - s.shift

    def alpha(s, y):
        y = np.abs(y); return np.where(y <= s.de, (1 + s.e1) * y * y / (2 * s.de), (1 + s.e1) * (y - s.de / 2))

    def rho(s, X):                                               # X = Q|x|, returns Q rho
        return np.where(X <= s.r, X * X / (2 * s.r), X - s.r / 2)

    def Psi(s, X):                                               # Q Psi as a function of X = Q|x|
        lx = np.log(np.maximum(X, 1e-300)); T = 3 * s.x0 / s.iQ; lT = math.log(3 * s.x0) + s.lQ
        mid = s.C2 / 2 + s.C2 * (X - 1) + s.theta * (X * lx - X + 1)
        far = s.C2 / 2 + s.C2 * (X - 1) + s.theta * (T * lT - T + 1) + s.theta * lT * (X - T)
        return s.k1 * X + np.where(X <= 1, s.C2 * X * X / 2, np.where(X <= T, mid, far))

    def v(s, x, y, sg):
        X = np.abs(x) / s.iQ
        return s.alpha(y) * (sg - (s.c + s.b * sg * sg) * s.iQ) + s.iQ * (s.rho(X) * s.G(sg) - s.Psi(X))

    def B(s, F, x, y, sg, m):
        """B_1/Q for data F/Q... : F enters as k F (F = <|phi| omega>, normalized by m = 1 of the parent)"""
        return np.minimum(m * sg, s.k * F + m * s.v(x, y, sg))


def test(p, n, name, seedmoves=1):
    """random splittings with m_- = 1 <= m_+"""
    worst, w2, cnt, act = -np.inf, None, 0, 0
    for rep in range(n):
        N = 200000
        lx = rng.uniform(-p.lQ - 3, 0.5, N); x = np.exp(lx) * (rng.random(N) > 0.02)
        y = np.where(rng.random(N) < 0.5, rng.uniform(-1.1, 1.1, N), np.exp(rng.uniform(-p.lQ, 0, N)) * rng.choice([-1, 1], N))
        y = np.where(rng.random(N) < 0.1, 0, y)
        sg = np.where(rng.random(N) < 0.3, np.exp(rng.uniform(-p.lQ, 0, N)), rng.uniform(p.iQ, 1, N)); sg = np.where(rng.random(N) < 0.1, 1, sg)
        sm = np.where(rng.random(N) < 0.3, np.exp(rng.uniform(-p.lQ, 0, N)) * sg, rng.uniform(0, 1, N) * sg); sm = np.clip(sm, p.iQ, None)
        near = rng.random(N) < 0.4                               # small steps in sigma
        sm = np.where(near, np.clip(sg - np.abs(rng.normal(size=N)) * 10.0 ** rng.uniform(-6, -0.5, N) * rng.choice([-1, 1], N), p.iQ, None), sm)
        sp = 2 * sg - sm
        ok = sp >= p.iQ
        kind = rng.integers(0, 5, N)
        X = np.where(kind == 0, -x * (1 + rng.normal(size=N) * 10.0 ** rng.uniform(-9, -0.3, N)),
                     np.where(kind == 1, x * rng.uniform(-1.5, 1.5, N), np.where(kind == 2, x * rng.normal(size=N) * 10.0 ** rng.uniform(-6, 0, N),
                     np.where(kind == 3, np.exp(rng.uniform(-p.lQ - 3, 0.5, N)) * rng.choice([-1, 1], N), -x))))
        Y = np.where(rng.random(N) < 0.7, np.abs(X) * rng.choice([-1, 1], N), X * rng.uniform(-1, 1, N))
        # smallest admissible m_+ and a random larger one
        mpmin = np.maximum(1.0, sp); mp = np.where(rng.random(N) < 0.7, mpmin, np.minimum(mpmin * np.exp(np.abs(rng.normal(size=N))), sp / p.iQ))
        mp = np.maximum(mp, mpmin)
        xp, xm = x + X, x - X
        Fp, Fm = np.abs(xp) * mp, np.abs(xm) * 1.0               # smallest F: hardest case, F enters linearly
        ex = np.where(rng.random(N) < 0.2, np.abs(rng.normal(size=N)) * np.maximum(np.abs(X), p.iQ) * 1e-3, 0); Fp = Fp + ex
        F = (Fp + Fm) / 2
        b0 = p.B(F, x, y, sg, 1.0); bp = p.B(Fp, xp, y + Y, sp / mp, mp); bm = p.B(Fm, xm, y - Y, sm, 1.0)
        d = (bp + bm) / 2 - b0
        scale = np.maximum.reduce([np.abs(b0), p.k * F, sg, np.abs(bp), np.abs(bm)]) * 2.3e-16 * 40 + 1e-300
        q = np.where(ok, d / np.maximum(np.maximum(x, np.abs(X)), 1e-300) , -np.inf); bad = ok & (d > scale)
        cnt += bad.sum(); act += (ok & (b0 < sg)).sum()
        i = np.argmax(np.where(bad, q, -np.inf)) if bad.any() else None
        if i is not None and q[i] > worst:
            worst, w2 = q[i], (x[i] / p.iQ, y[i], sg[i], X[i] / max(x[i], 1e-300), Y[i] / max(abs(X[i]), 1e-300), sp[i], mp[i])
    print("%-58s violations beyond rounding: %d of %d splittings (%d with B_1(V) < w)%s" % (name, cnt, n * 200000, act,
          "" if w2 is None else "; worst gain/|x| %.2e at Q|x| = %.3g, y = %.3g, sigma = %.3f, X/x = %.3f, Y/|X| = %.2f, sigma_+ = %.3f, m_+ = %.3f" % ((worst,) + w2)), flush=True)
    return cnt


L10 = math.log(10)
good = [Par(0.95, 0.80, 0.01, 0.02, 0.05, 1e-3, 1e-5, 1e-4, 8 * L10), Par(0.85, 0.78, 0.004, 0.01, 0.02, 1e-3, 1e-6, 1e-4, 12 * L10),
        Par(0.80, 0.77, 0.002, 0.01, 0.01, 1e-3, 1e-6, 1e-4, 100 * L10), Par(0.77, 0.7625, 5e-4, 5e-3, 2.5e-3, 5e-4, 1e-7, 2e-5, 200 * L10)]
for p in good:
    print("theta = %.3f, theta' = %.4f: mu = %.4f, G_* = %.3f, kappa_1 = %.3g, C_2 = %.3g, conditions %s" % (p.theta, p.thp, p.mu, p.Gs, p.k1, p.C2, p.P))
    test(p, 25, "  log10 Q = %d" % round(p.lQ / L10))
print("mutations (violations expected):")
p = Par(0.72, 0.70, 0.002, 0.01, 0.01, 1e-3, 1e-6, 1e-4, 100 * L10, strict=False); print("  mu = %.4f" % p.mu)
test(p, 10, "  theta = 0.72 < 4/(8-e)")
p = Par(0.80, 0.77, 0.002, 0.01, 0.01, 1e-3, 1e-6, 1e-4, 100 * L10, strict=False, C2=3.0); test(p, 10, "  C_2 = 3, too small")
p = Par(0.80, 0.77, 0.002, 0.01, 0.01, 1e-3, 1e-6, 1e-4, 12 * L10, strict=False, b=0.0); test(p, 10, "  b = 0")
