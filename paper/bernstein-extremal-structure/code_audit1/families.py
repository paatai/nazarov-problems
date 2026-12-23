# Curated by Paata Ivanisvili
# Families I and II of Section 3: Remez algorithm in multiple precision; checks of Lemma 3.1, Lemma 3.2,
# inequality (3.4), the identity of Remark 3.4 and formulas (6.2)-(6.4) at finite degree.  Evidence only.
import sys
from mpmath import mp, mpf, matrix, lu_solve, cos, sin, pi, sqrt, acos, asin, findroot, quad, mpc, cosh, sinh, log, exp

mp.dps = 60


def remez(f, deg, extra=None, n_it=30):
    """best approximation of f on [0,1] by polynomials of degree <= deg; returns (coeffs, err)."""
    n = deg + 2
    X = [(1 - cos(pi * j / (n - 1))) / 2 for j in range(n)]
    for it in range(n_it):
        A = matrix(n, n)
        b = matrix(n, 1)
        for i in range(n):
            for j in range(deg + 1):
                A[i, j] = X[i] ** j if j else mpf(1)
            A[i, deg + 1] = (-1) ** i
            b[i] = f(X[i])
        sol = lu_solve(A, b)
        c = [sol[j] for j in range(deg + 1)]
        E = sol[deg + 1]
        err = lambda t: f(t) - sum(c[j] * t ** j if j else c[0] for j in range(deg + 1))
        # new extrema: refine on intervals between consecutive zeros
        zs = []
        for i in range(n - 1):
            a, bb = X[i], X[i + 1]
            fa = err(a)
            for _ in range(70):
                m = (a + bb) / 2
                if err(m) * fa > 0:
                    a = m
                else:
                    bb = m
            zs.append((a + bb) / 2)
        ends = [mpf(0)] + zs + [mpf(1)]
        newX = []
        for i in range(n):
            a, bb = ends[i], ends[i + 1]
            sg = 1 if err(X[i]) > 0 else -1
            if i == 0 or i == n - 1:
                cand = mpf(0) if i == 0 else mpf(1)
            g = (sqrt(5) - 1) / 2
            lo, hi = sqrt(a), sqrt(bb)
            x1, x2 = hi - g * (hi - lo), lo + g * (hi - lo)
            f1, f2 = sg * err(x1 ** 2), sg * err(x2 ** 2)
            for _ in range(110):
                if f1 < f2:
                    lo, x1, f1 = x1, x2, f2
                    x2 = lo + g * (hi - lo)
                    f2 = sg * err(x2 ** 2)
                else:
                    hi, x2, f2 = x2, x1, f1
                    x1 = hi - g * (hi - lo)
                    f1 = sg * err(x1 ** 2)
            best = ((lo + hi) / 2) ** 2
            if i in (0, n - 1) and sg * err(cand) >= sg * err(best):
                best = cand
            newX.append(best)
        mx = max(abs(err(t)) for t in newX)
        X = newX
        if abs(mx - abs(E)) < mpf(10) ** (-40) * mx:
            break
    return c, abs(E), X


def family(p, m, kind, factor=None):
    al = mpf(p) / 2
    r = int(p // 2)
    sg = (-1) ** r
    if kind == 1:
        c, M, X = remez(lambda t: t ** al if t > 0 else mpf(0), m)
        return c, M, m + 1
    c0, M0, X = remez(lambda t: t ** al if t > 0 else mpf(0), m - 1)
    M = M0 * factor
    sign = sg * (-1) ** m

    def e(cc):
        q, E, X = remez(lambda t: (t ** al if t > 0 else mpf(0)) - cc * t ** m, m - 1)
        return E, q
    lo, hi = mpf(0), mpf(sign)
    while e(hi)[0] < M:
        hi *= 2
    # secant / regula falsi on the convex function e(c) - M
    a, b = lo, hi
    fa, fb = M0 - M, e(hi)[0] - M
    for _ in range(60):
        cc = b - fb * (b - a) / (fb - fa)
        fc = e(cc)[0] - M
        a, fa, b, fb = b, fb, cc, fc
        if abs(fc) < mpf(10) ** (-35) or fb == fa:
            break
    E, q = e(b)
    return q + [b], E, m


def check(p, m, kind, factor=None):
    s = abs(sin(pi * mpf(p) / 2))
    r = int(p // 2)
    sg = (-1) ** r
    a, M, ell = family(p, m, kind, factor)
    eps = [sg * (-1) ** j * a[j] for j in range(m + 1)]
    G = lambda z: sg * (sum(a[j] * z ** (2 * j) if j else a[0] for j in range(m + 1)) - z ** mpf(p)) / M
    signs = "".join("+" if t > 0 else "-" for t in eps)
    # zeros of G - c in the open first quadrant by the argument principle (numerical winding number)
    def arg_change(c):
        pts = []
        R = mpf(6)
        N = 4000
        import cmath
        for k in range(1, N):
            pts.append(mpc(R * mpf(k) / N, mpf(10) ** (-6)))
        for k in range(0, 1200):
            t = pi / 2 * mpf(k) / 1200
            pts.append(R * mpc(cos(t), sin(t)))
        for k in range(0, N):
            pts.append(mpc(mpf(10) ** (-9), R * (1 - mpf(k) / N) ** 3))
        tot = mpf(0)
        prev = None
        for z in pts + [pts[0]]:
            w = G(z) - c
            if prev is not None:
                q = w / prev
                tot += mp.atan2(q.imag, q.real)
            prev = w
        return tot / (2 * pi)
    # inequality (3.4) by continuation of Phi = arccos G along rays from the segment (0,1)
    viol = 0
    lo_, hi_ = mpf(10), mpf(-10)
    import random
    random.seed(1)
    for _ in range(12):
        x = mpf(random.random()) * mpf("1.6") + mpf("0.02")
        y = mpf(random.random()) * mpf("1.2") + mpf("0.02")
        # path: iy' small on the imaginary axis -> start at small point near 0 inside Q where Phi ~ 0
        z0 = mpc(mpf(10) ** (-12), mpf(10) ** (-12))
        w = acos(G(z0))
        if w.imag < 0:
            w = -w
        steps = 400
        for k in range(1, steps + 1):
            z = mpc(x, y) * (mpf(k) / steps) ** 4 + z0
            v = acos(G(z))
            cands = []
            for sgn in (1, -1):
                base = sgn * v
                k0 = mp.nint((w.real - base.real) / (2 * pi))
                cands.append(base + 2 * pi * k0)
            w = min(cands, key=lambda t: abs(t - w))
        d = w.real - 2 * ell * asin(mpc(x, y)).real
        lo_, hi_ = min(lo_, d), max(hi_, d)
    print("p=%s m=%d kind=%d ell=%d  n^p M=%s  L/|s| form L=%s  signs eps_0..eps_m: %s" % (
        p, m, kind, ell, mp.nstr((2 * m) ** mpf(p) * M, 10), mp.nstr((2 * m) ** mpf(p) * M / s, 8), signs))
    print("     range of Re Phi - 2 ell Re arcsin over 12 points / pi: [%s, %s];  zeros of G-c in Q (c=-0.9,0,0.6): %s" % (
        mp.nstr(lo_ / pi, 6), mp.nstr(hi_ / pi, 6), " ".join(mp.nstr(arg_change(mpf(c)), 4) for c in ("-0.9", "0", "0.6"))))
    # (6.2)-(6.4) at finite degree on the imaginary axis (family I)
    if kind == 1:
        n = 2 * m
        minW, minvp = mpf(10) ** 9, mpf(10) ** 9
        for k in range(1, 40):
            x = mpf(k) / 2
            ch = sum(eps[j] * (x / n) ** (2 * j) if j else eps[0] for j in range(m + 1)) / M - sg * mp.expjpi(-mpf(p) / 2) * (x / n) ** mpf(p) / M
            W = sum((p - 2 * j) * eps[j] * (x / n) ** (2 * j) if j else p * eps[0] for j in range(m + 1)) / M
            minW = min(minW, W)
            psi = mp.acosh(ch)
            u, v = psi.real, psi.imag
            vp = sin(v) * (W * cosh(u) - p * cos(v))
            minvp = min(minvp, vp)
            assert v > 0 and u > 0
        print("     min W = %s (>= p), min x|sinh psi|^2 v' = %s" % (mp.nstr(minW, 8), mp.nstr(minvp, 5)))
    return a, M


if __name__ == "__main__":
    for p, m in ((0.5, 5), (1, 6), (3, 6), (4.5, 6), (5, 7)):
        check(p, m, 1)
        check(p, m, 2, factor=mpf("1.7"))
