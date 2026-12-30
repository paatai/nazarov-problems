# Curated by Paata Ivanisvili
"""One modified block: explicit lists of exact rational frequencies.
Everything on the left of a comparison comes from the direct sum over the list,
not from the product formula."""
from fractions import Fraction as F
import math
import numpy as np


def coeffs(n):
    c = [1]
    for _ in range(4):
        d = [0] * (len(c) + n - 1)
        for i, x in enumerate(c):
            for j in range(n):
                d[i + j] += x
        c = d
    assert sum(c) == n**4 and len(c) == 4 * n - 3 and min(c) > 0
    return [F(x, n**3) for x in c]


def block(L, r, n, b, R=F(0)):
    """(P, list of (frequency, coefficient)); the additional frequencies have coefficient 0"""
    P = L + r - b
    c = coeffs(n)
    out = []
    for i in range(4 * n - 3):
        for l in range(L):
            out.append((R + i * P + l, (-1) ** (i * r + l) * c[i]))
        if i < 4 * n - 4:
            last = R + i * P + L - 1
            for s in range(1, r):
                out.append((last + s * (r + 1 - b) / r, F(0)))
    return P, out


def direct(freq, coef, t, chunk=4000):
    out = np.empty(len(t), complex)
    for a in range(0, len(t), chunk):
        out[a:a + chunk] = np.exp(2j * np.pi * np.outer(t[a:a + chunk], freq)) @ coef
    return out


def exact_checks(L, r, n, b):
    P, bl = block(L, r, n, b)
    fr = [x for x, _ in bl]
    gaps = {y - x for x, y in zip(fr, fr[1:])}
    ok = all(isinstance(x, F) or isinstance(x, int) for x in fr)
    ok &= len(set(fr)) == len(fr) and fr == sorted(fr)
    ok &= gaps <= {F(1), 1 + (1 - b) / r}
    ok &= all(1 <= g < 1 + F(1, r) for g in gaps)
    ok &= len(bl) == (4 * n - 3) * L + (4 * n - 4) * (r - 1) <= 4 * n * (L + r - 1)
    ok &= sum(abs(a) for _, a in bl) == n * L
    ok &= fr[-1] == (4 * n - 4) * P + L - 1
    # covering of [1/(2P),1/2] by U_1..U_M, M = floor((L+r)/2), and the size of the harmonic sum
    M = (L + r) // 2
    ok &= (M + F(1, 2)) / P >= F(1, 2)
    hs = sum(1.0 / (2 * m - 1) for m in range(1, M + 1))
    ok &= hs <= 2 * math.log(L + r)
    ok &= F(L + r) / P <= F(6, 5) and L <= P
    return ok


def numeric_checks(L, r, n, b, dens=24):
    P, bl = block(L, r, n, b)
    fr = np.array([float(x) for x, a in bl if a != 0])
    co = np.array([float(a) for x, a in bl if a != 0])
    Pf, bf = float(P), float(b)
    G = int(dens * (fr[-1] + 10)) * 2
    tau = (np.arange(G) + 0.5) / G
    h = direct(fr, co, tau - 0.5)
    y = Pf * tau + bf / 2
    S = np.exp(2j * np.pi * np.outer(y, np.arange(n))).sum(1)
    D = S**4 / n**3
    E = np.exp(2j * np.pi * np.outer(tau, np.arange(L))).sum(1)
    err = np.abs(h - D * E).max()
    aE = np.abs(E)
    cut = r * np.pi / 2
    scale = np.minimum(1, cut / np.maximum(aE, 1e-300))
    u = np.abs(h) * scale
    v = np.abs(h) * (1 - scale)
    sym = np.abs(v - v[::-1]).max()
    # pointwise bound for E'' (both halves; the second one after tau -> 1-tau)
    sig = np.minimum(tau, 1 - tau)
    ptw = (np.maximum(aE - cut, 0) - (np.abs(np.sin(np.pi * y)) + np.pi * bf / 2) / (2 * sig)).max()
    iu = (u**2).mean()
    left0 = v[tau <= 1 / (2 * Pf)].sum() / G
    left1 = v[(tau > 1 / (2 * Pf)) & (tau <= 0.5)].sum() / G
    right1 = v[(tau > 0.5) & (tau < 1 - 1 / (2 * Pf))].sum() / G
    right0 = v[tau >= 1 - 1 / (2 * Pf)].sum() / G
    b0 = 1 / (3 * (n * bf) ** 3)
    b1 = 4 * np.pi / 3 * (bf + 1 / n) * math.log(L + r)
    bound_v = 9 * ((bf + 1 / n) * math.log(L + r) + (n * bf) ** -3)
    # every single U_m
    worst = 0
    for m in range(1, (L + r) // 2 + 1):
        for s in (tau, 1 - tau):
            sel = (s >= (m - .5) / Pf) & (s <= (m + .5) / Pf) & (s <= .5)
            q = v[sel].sum() / G / ((np.pi / (2 * n) + 2 * np.pi * bf / 3) / (2 * m - 1))
            worst = max(worst, q)
    return dict(err=err, sym=sym, ptw=ptw, iu=iu, bu=4 * r * r * n, left0=left0, right0=right0, b0=b0,
                left1=left1, right1=right1, b1=b1, iv=v.mean(), bv=bound_v, Um=worst)


if __name__ == "__main__":
    cnt = 0
    for L in (2, 4, 6, 8, 10, 32):
        for r in list(range(1, 12)) + [50, 101]:
            for n in (1, 2, 3, 5):
                for b in (F(1, 2), F(1, 3), F(1, 7), F(1, 100)):
                    assert exact_checks(L, r, n, b), (L, r, n, b)
                    cnt += 1
    print("exact checks (gaps, count, moduli, last frequency, covering, harmonic sum, 6/5): %d cases, all true" % cnt)
    print()
    print(" L   r  n   b      |h-DE|   sym      ptw<=0    int|u|^2   4r^2n | v:[0,1/2P] [1-1/2P,1]  bound | v: left   right   bound | int|v|   bound   max_m U_m/bound")
    bad = 0
    for (L, r, n, b) in [(2, 1, 1, F(1, 2)), (2, 1, 4, F(1, 2)), (2, 2, 1, F(1, 2)), (2, 2, 4, F(1, 2)), (2, 3, 4, F(1, 2)),
                         (2, 40, 3, F(1, 2)), (2, 41, 3, F(1, 5)), (4, 2, 3, F(1, 3)), (4, 3, 3, F(1, 3)), (8, 2, 6, F(1, 4)),
                         (8, 3, 6, F(1, 4)), (16, 2, 8, F(1, 4)), (16, 3, 8, F(1, 4)), (32, 2, 10, F(1, 5)), (32, 3, 10, F(1, 5)),
                         (64, 2, 12, F(1, 6)), (64, 3, 12, F(1, 6)), (64, 1, 12, F(1, 6)), (64, 7, 6, F(1, 2)), (32, 2, 4, F(1, 50)),
                         (32, 3, 4, F(1, 50))]:
        q = numeric_checks(L, r, n, b)
        fine = (q['err'] < 1e-8 and q['sym'] < 1e-8 and q['ptw'] <= 1e-9 and q['iu'] <= q['bu'] and q['left0'] <= q['b0'] and q['right0'] <= q['b0']
                and q['left1'] <= q['b1'] and q['right1'] <= q['b1'] and q['iv'] <= q['bv'] and q['Um'] <= 1)
        bad += not fine
        print("%2d %3d %2d %5s  %.1e  %.1e  %+.3f  %8.3f %7d | %.5f  %.5f  %9.4f | %.4f  %.4f  %7.3f | %.4f  %9.3f   %.3f %s" % (
            L, r, n, b, q['err'], q['sym'], q['ptw'], q['iu'], q['bu'], q['left0'], q['right0'], q['b0'], q['left1'], q['right1'], q['b1'],
            q['iv'], q['bv'], q['Um'], "" if fine else "<-- FAILS"))
    print("violations:", bad)
