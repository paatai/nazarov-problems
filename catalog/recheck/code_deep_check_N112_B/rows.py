# Curated by Paata Ivanisvili
"""Polynomial majorants for the determinant estimate (Section 25.3, idea of the text, own coefficients):
   U(eta*min(d,1)) <= Y d^2 + B d h + X h^2 + J d h^2 + P h^3 + C h^4   for all real d,h,   U(x)=-log(1-x)-x.
Candidates come from a linear program; every candidate is then PROVED in ball arithmetic (verify_row).  Output: rows.json"""
from ivl import *
import json, sys
import numpy as np
from scipy.optimize import linprog


def Uf(x):
    return -np.log1p(-x) - x


def U(x):
    return -(1 - x).log() - x


d_ = np.concatenate([np.linspace(-9, -1, 13), np.linspace(-.9, .8, 35), np.linspace(.82, 1.0, 37), np.linspace(1.02, 1.6, 20), np.linspace(1.7, 3, 14), np.linspace(3.3, 11, 10)])
h_ = np.concatenate([np.linspace(-9, -1.3, 14), np.linspace(-1.1, 2, 42), np.linspace(2.2, 9, 14)])
Dg, Hg = [a.ravel() for a in np.meshgrid(d_, h_, indexing='ij')]
k_ = (np.abs(Dg) + np.abs(Hg)) > 1e-9
Dg, Hg = Dg[k_], Hg[k_]
s_ = np.maximum(1e-3, Dg ** 2 + Hg ** 2)
A_ = np.stack([Dg ** 2, Dg * Hg, Hg ** 2, Dg * Hg ** 2, Hg ** 3, Hg ** 4], 1) / s_[:, None]
th = np.linspace(0, np.pi, 48, endpoint=False)
A2 = np.stack([np.cos(th) ** 2, np.cos(th) * np.sin(th), np.sin(th) ** 2, 0 * th, 0 * th, 0 * th], 1)


def lp(eta, cost):
    b = np.concatenate([Uf(eta * np.minimum(Dg, 1)) / s_, eta * eta / 2 * np.cos(th) ** 2]) + 2e-3
    r = linprog(cost, A_ub=-np.vstack([A_, A2]), b_ub=-b, bounds=[(0, None), (None, None), (None, None), (0, None), (None, None), (1e-3, None)], method='highs')
    return r.x


def verify_row(eta, row):
    """complete the square in h:  C(h^2+Ph/(2C)+t d)^2 + [X-P^2/(4C)+(J-2Ct)d] h^2 + (B-Pt) d h + (Y-Ct^2) d^2.
    On an interval of d it suffices to find t with a:=X-P^2/(4C)+(J-2Ct)d>0 and 4a(Y-Ct^2-r)>(B-Pt)^2, r>=U(eta min(d,1))/d^2."""
    Y, B, X, J, P, C = [Q(v) for v in row]
    Yf, Bf, Xf, Jf, Pf, Cf = [float(v) for v in row]
    e = Q(eta)

    def rbound(d0, d1):
        # U(eta d)/d^2 is increasing on (-inf,1], and U(eta)/d^2 decreasing beyond 1
        if d1 <= 1:
            x = e * Q(d1)
            if abs(float(d1)) < 1e-6:
                return e * e / 2 * (1 + abs(x)) ** 2
            return U(x) / Q(d1) ** 2
        if d0 >= 1:
            return U(e) / Q(d0) ** 2
        return U(e)

    def good(d0, d1, inf=0):
        r = rbound(d0, d1) if inf == 0 else (rbound(d0, d0) if inf < 0 else U(e) / Q(d0) ** 2)
        if inf < 0:
            r = U(e * Q(d0)) / Q(d0) ** 2          # increasing in d: value at the right end d0 bounds the ray d<=d0
        rf = float(r.upper()); mid = float(d0 + d1) / 2 if inf == 0 else float(d0)
        best = None
        base = Jf / (2 * Cf)
        for t in np.concatenate([np.linspace(-3, 3, 121) * max(.2, abs(base)), [base]]):
            if inf and abs(t - base) > 1e-12 and (Jf - 2 * Cf * t) * inf < 0:
                continue
            a = min(Xf - Pf * Pf / 4 / Cf + (Jf - 2 * Cf * t) * float(dd) for dd in ((d0, d1) if inf == 0 else (d0,)))
            if a <= 0:
                continue
            m = 4 * a * (Yf - Cf * t * t - rf) - (Bf - Pf * t) ** 2
            if best is None or m > best[0]:
                best = (m, t)
        if best is None or best[0] <= 0:
            return False
        t = Q(Fraction(best[1])) if inf == 0 else (J / (2 * C) if abs(best[1] - base) < 1e-12 else Q(Fraction(best[1])))
        ends = [Q(d0), Q(d1)] if inf == 0 else [Q(d0)]
        slope = J - 2 * C * t
        for dd in ends:
            a = X - P * P / (4 * C) + slope * dd
            if not (a > 0 and 4 * a * (Y - C * t * t - r) > (B - P * t) ** 2):
                return False
        if inf and not (abs(best[1] - base) < 1e-12 or (slope * inf > 0)):
            return False
        return True

    D0 = Fraction(12)
    if not (good(-D0, None, -1) and good(D0, None, 1)):
        return False
    st = [(-D0, Fraction(-1)), (Fraction(-1), Fraction(0)), (Fraction(0), Fraction(1)), (Fraction(1), Fraction(3)), (Fraction(3), D0)]
    n = 0
    while st:
        a, b = st.pop()
        if good(a, b):
            n += 1; continue
        if b - a < Fraction(1, 2000):
            return False
        m = (a + b) / 2
        st += [(a, m), (m, b)]
    return n


def geom(n):
    r4 = 3 / ((n - 1) * (n + 1)); d4 = n * (n + 2) * (n + 4) * (n + 6); L4 = r4 * d4 / (n * n * 2)
    r6 = -15 / ((n - 1) * (n + 1) * (n + 3)); d6 = d4 * (n + 8) * (n + 10); L6 = r6 * d6 / (n ** 3 * 24)
    m2 = .75 * (n + 4) * (n + 6) / (n + 2) ** 2; m3 = 4 * L4 * m2 / (n + 4); m4 = m2 * L4 ** 2 / (2 * (n + 4) * (n + 6))
    ph = lambda s: 1 - 10 / s + 36 / (s * (s + 2))
    return m2, m3, m4, m3 * ph(n + 6), 12 * L6 * m2 / ((n + 4) * (n + 6)) * ph(n + 8)


if __name__ == "__main__":
    out = {}
    n = 118
    m2, m3, m4, j1, j2 = geom(n)
    D4 = 1 - (n - 2) / (4 * (n + 2))
    for e100 in (8, 10, 12, 15, 18, 22, 27, 33, 40):
        eta = Fraction(100, 100 + e100); ef = float(eta); G = float(Uf(ef))
        rows = [[Fraction(str(round(G + 2e-4, 4))), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1, 1000)]]
        rows = []
        for rest in (.12, .25, .4, .6, .8, 1.1):
            for q, tau, om in ((6., 170., 0.), (8., 250., 60.), (4., 60., 0.)):
                v6 = tau - 9 * n / (n + 8) * q - 6
                c = np.array([rest + D4, .75, m2, j1 * q + j2 * v6, m3 * q, m4 * (8 * om + 52 * ((q - 2) * q + 2 * q))])
                x = lp(ef, c)
                row = [Fraction(int(round(v * 10 ** 5)), 10 ** 5) for v in x]
                row[0] += Fraction(1, 2000); row[2] += Fraction(1, 2000)
                if any(max(abs(float(a - b)) for a, b in zip(row, r)) < .03 for r in rows):
                    continue
                k = verify_row(eta, row)
                for bump in (1, 2, 4):
                    if not k:
                        row[0] += Fraction(bump, 400); row[2] += Fraction(bump, 400)
                        k = verify_row(eta, row)
                if k:
                    rows.append(row)
        # the plain row
        plain = None
        out[e100] = [[str(v) for v in r] for r in rows]
        print("eps", e100 / 100, "Gamma %.4f" % G, "proved rows:", len(rows), flush=True)
    with open("rows.json", "w") as fh:
        fh.write("# Curated by Paata Ivanisvili\n"); json.dump(dict(rows=out), fh, indent=0)
