# Curated by Paata Ivanisvili
"""Audit check of Theorem B: one-step inequality of B_1 for all kinds of admissible splittings, written from the statement (formulas (8), (9)),
independent of code_A.  Parameters are chosen by the rules (P0)-(P5), which are also tested.  Evaluation is done in the scaled variables
v = B_1/(Q m), so Q = 1e6 ... 1e200 is possible.  Reported: the largest value of  mean(B_1(V_+),B_1(V_-)) - B_1(V)  divided by Q m |f|-scale.
Also: mutation tests (theta below 4/(8-e); mu <= 0; b = 0; C_2 too small) must produce violations.
usage: python3 check_supersolution.py
"""
import math
import warnings
import numpy as np
warnings.filterwarnings("ignore")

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


def excess(p, X0, y, sg, dX, Y, D, jump):
    """Q * [ mean of the two values - value at the midpoint ] for G~, computed without cancellation of the alpha terms; X0 = Q x, dX = Q X.
    jump: the half with sigma+D has m_+ = sigma+D (condition (C5)); otherwise both halves have the same m (condition (C4))."""
    iQ = p.iQ; al = p.alpha(y); A1 = 1 + p.e1
    q0 = np.abs(y) <= p.de

    def diff(Yq):                                                # alpha(y+Yq) - alpha(y), Yq in units of 1/Q
        y1 = y + Yq * iQ; same_lin = (np.abs(y) >= p.de) & (np.abs(y1) >= p.de) & (y * y1 > 0); quad = q0 & (np.abs(y1) <= p.de)
        return np.where(same_lin, A1 * np.sign(y) * Yq, np.where(quad, A1 * (2 * y + Yq * iQ) * Yq / (2 * p.de), (p.alpha(y1) - al) / iQ))
    dp, dm = diff(Y), diff(-Y)                                   # in units of 1/Q
    xp, xm = np.abs(X0 + dX), np.abs(X0 - dX); sp, sm = sg + D, sg - D
    a = 0.5 * sg * (dp + dm) + 0.5 * D * (dp - dm)
    if jump:
        a = a - (0.5 * sp * (p.c + p.b) * (al + dp * iQ) + 0.5 * (p.c + p.b * sm * sm) * (al + dm * iQ) - al * (p.c + p.b * sg * sg))
        r = 0.5 * sp * (p.rho(xp) * p.G(1.0) - p.Psi(xp)) + 0.5 * (p.rho(xm) * p.G(sm) - p.Psi(xm)) - p.rho(np.abs(X0)) * p.G(sg) + p.Psi(np.abs(X0))
    else:
        a = a - (0.5 * (p.c + p.b * sp * sp) * (al + dp * iQ) + 0.5 * (p.c + p.b * sm * sm) * (al + dm * iQ) - al * (p.c + p.b * sg * sg))
        r = 0.5 * (p.rho(xp) * p.G(sp) - p.Psi(xp)) + 0.5 * (p.rho(xm) * p.G(sm) - p.Psi(xm)) - p.rho(np.abs(X0)) * p.G(sg) + p.Psi(np.abs(X0))
    err = 1e-14 * (p.Psi(np.maximum(np.maximum(xp, xm), np.abs(X0))) + np.abs(dp) + np.abs(dm) + al * p.c) + 1e-300
    return a + r, err


def test2(p, n, name):
    out = []
    for jump in (False, True):
        cnt, tot, worst, ww, close = 0, 0, -np.inf, None, -np.inf
        for rep in range(n):
            N = 200000; u = rng.random
            lx = np.where(u(N) < 0.35, rng.uniform(-30, 3, N), rng.uniform(-3, p.lQ + math.log(p.x0), N)); X0 = np.exp(lx) * (u(N) > 0.05)
            y = np.where(u(N) < 0.5, rng.uniform(-1.2, 1.2, N), rng.choice([-1, 1], N) * np.where(u(N) < 0.5, p.de * (1 + 0.1 * rng.normal(size=N)), 10.0 ** rng.uniform(-30, 0, N)))
            if jump:
                sg = 1 - (1 - p.om) / 2 * u(N) ** 2 * (u(N) > 0.2); D = np.maximum(1 + p.om - sg, 0) + u(N) * np.maximum(2 * sg - 1 - p.om, 0) * 0.999999
                D = np.where(u(N) < 0.1, sg - p.iQ, D); D = np.where(u(N) < 0.2, sg - np.clip(p.thp / 2 - p.tau + 0.02 * rng.normal(size=N), p.iQ, None), D)
                ok = (sg - D >= p.iQ) & (sg + D >= 1 + p.om)
                k = rng.integers(0, 4, N)
                dX = np.where(k == 0, -X0, np.where(k == 1, -X0 * (1 + rng.normal(size=N) * 10.0 ** rng.uniform(-10, 0, N)),
                              np.where(k == 2, X0 * rng.uniform(-2, 2, N), rng.choice([-1, 1], N) * np.exp(rng.uniform(-6, p.lQ, N)))))
            else:
                sg = np.where(u(N) < 0.7, u(N) * (1 + p.om), np.exp(rng.uniform(-min(p.lQ, 600), 0, N))); sg = np.clip(sg, p.iQ, 1 + p.om)
                dmax = np.minimum(sg - p.iQ, 1 + p.om - sg); D = dmax * np.where(u(N) < 0.5, u(N), 10.0 ** rng.uniform(-8, 0, N))
                g = p.thp * p.dlp(sg + p.tau); ax = np.maximum(X0, 1e-300)
                B = np.where(np.abs(y) <= p.de, (1 + p.e1) * np.abs(y) / p.de, 1 + p.e1) + np.where(ax < p.r, ax / p.r, 1) * np.abs(g)
                A = np.where(ax < 1, p.C2, p.theta / ax)
                dX = D * B / A * np.where(u(N) < 0.5, np.exp(0.5 * rng.normal(size=N)), 10.0 ** rng.uniform(-3, 2, N)) * rng.choice([-1, 1], N)
                lim = p.x0 / p.iQ
                ok = (np.abs(X0 + dX) <= lim) & (np.abs(X0 - dX) <= lim)
            Y = np.where(u(N) < 0.8, np.abs(dX) * rng.choice([-1, 1], N), dX * rng.uniform(-1, 1, N))
            e, err = excess(p, X0, y, sg, dX, Y, D, jump)
            e = np.where(ok, e, -np.inf); bad = e > err; cnt += bad.sum(); tot += ok.sum()
            rel = e / np.maximum(np.maximum(np.abs(dX), 1e-300), X0 if jump else 0)
            close = max(close, rel[~bad & ok & (np.abs(dX) > 0)].max())
            if bad.any():
                i = np.argmax(np.where(bad, rel, -np.inf))
                if rel[i] > worst: worst, ww = rel[i], (X0[i], y[i], sg[i], dX[i] / max(X0[i], 1e-300), D[i])
        out.append(cnt)
        print("%-34s %s: %d of %d violated%s" % (name, "(C5)" if jump else "(C4)", cnt, tot, ("; largest excess/|x| %.2e" % close if jump else "") if not cnt else
              "; worst %.2e at Q|x| = %.3g, y = %.3g, sigma = %.4f, X/x = %.3f, D = %.4f" % ((worst,) + ww)), flush=True)
    return out


L10 = math.log(10)
good = [Par(0.95, 0.80, 0.01, 0.02, 0.05, 1e-3, 1e-5, 1e-4, 8 * L10), Par(0.85, 0.78, 0.004, 0.01, 0.02, 1e-3, 1e-6, 1e-4, 12 * L10),
        Par(0.80, 0.77, 0.002, 0.01, 0.01, 1e-3, 1e-6, 1e-4, 100 * L10), Par(0.77, 0.7625, 5e-4, 5e-3, 2.5e-3, 5e-4, 1e-7, 2e-5, 200 * L10)]
for p in good:
    print("theta = %.3f, theta' = %.4f: mu = %.4f, G_* = %.3f, kappa_1 = %.3g, C_2 = %.3g, conditions %s" % (p.theta, p.thp, p.mu, p.Gs, p.k1, p.C2, p.P))
    test(p, 25, "  log10 Q = %d" % round(p.lQ / L10))
    test2(p, 25, "  the same, cancellation-free")
print("mutations (violations expected):")
p = Par(0.72, 0.70, 0.002, 0.01, 0.01, 1e-3, 1e-6, 1e-4, 100 * L10, strict=False); print("  mu = %.4f" % p.mu)
test(p, 10, "  theta = 0.72 < 4/(8-e)"); test2(p, 10, "  theta = 0.72 < 4/(8-e)")
p = Par(0.80, 0.77, 0.002, 0.01, 0.01, 1e-3, 1e-6, 1e-4, 100 * L10, strict=False, C2=3.0); test2(p, 10, "  C_2 = 3, too small")
p = Par(0.80, 0.77, 0.002, 0.01, 0.01, 1e-3, 1e-6, 1e-4, 12 * L10, strict=False, b=0.0); test2(p, 10, "  b = 0")
p = Par(0.80, 0.77, 0.002, 0.01, 0.01, 1e-3, 1e-6, 1e-4, 12 * L10, strict=False); p.theta = 0.72; test2(p, 10, "  theta replaced by 0.72 in Psi")
p = Par(0.80, 0.77, 0.002, 0.01, 0.01, 1e-3, 1e-6, 1e-4, 12 * L10, strict=False); p.k1 = 10.0; test2(p, 10, "  kappa_1 = 10, too small")
p = Par(0.80, 0.77, 0.002, 0.01, 0.05, 1e-3, 1e-6, 1e-4, 12 * L10, strict=False); test2(p, 10, "  eps_1 = 0.05, (P1) violated")
