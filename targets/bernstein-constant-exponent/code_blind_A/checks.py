"""Evidence only (floating point).

(A) P1: mu(p) (Remez + Richardson) against 1/2 - (p/4) log(e/(2p)) and against
    (1/2) max_y (y^p - y^2/4); the trial function and the measure of the report.
(B) P4: R(2k)/2*Gamma(2k) from the eigenvalue identity against the limit of
    n^{2k} E_n(x^{2k} log|x|) computed by the Remez algorithm.
"""
import numpy as np
from mpmath import mp, mpf, matrix, lu_solve, sin, pi, log, exp, quad, sinh, cos, nsum, inf
import remez_mu
from remez_mu import richardson


def small_p():
    print("p, mu(Remez), formula, mu-formula, (mu-formula)/(p^2 log^2(1/p)), mu - m/2 over the same")
    for p in ["0.2", "0.1", "0.05", "0.02", "0.01", "0.005", "0.002"]:
        a, b = remez_mu.mu(p, 14, 60)
        P = mpf(p)
        f = mpf(1) / 2 - P / 4 * log(exp(1) / (2 * P))
        y = (2 * P) ** (1 / (2 - P))
        m = y ** P - y * y / 4
        sc = P ** 2 * log(1 / P) ** 2
        print(p, mp.nstr(a, 14), mp.nstr(f, 12), mp.nstr(a - f, 6), mp.nstr((a - f) / sc, 6), mp.nstr((a - m / 2) / sc, 6), flush=True)


def trial_upper(p):
    """sup of the explicit error function of the report on a grid, with beta = m/2."""
    mp.dps = 20
    p = mpf(p)
    s = sin(pi * p / 2)
    y = (2 * p) ** (1 / (2 - p))
    m = y ** p - y * y / 4

    def I1(x):
        # integral over (0,1) in tau = t^p to resolve the singularity
        f0 = lambda tau: (tau ** (1 / p)) ** 3 / sinh(tau ** (1 / p)) / (x * x + tau ** (2 / p)) / p
        a = quad(f0, [0, 0.25, 0.5, 0.75, 0.9, 1])
        b = quad(lambda t: t ** (p + 2) / sinh(t) / (x * x + t * t), [1, 3, 8, 20, 60])
        return 2 * s / pi * (a + b)

    I0 = I1(mpf(0))
    beta = m / 2
    gam = I0 - 2 * beta
    pts = [mpf(10) ** (-k) for k in range(1, 8)] + [y * mpf(j) / 10 for j in range(1, 40)] + [mpf(j) / 10 for j in range(3, 80)]
    vals = [beta * cos(x) + sin(x) / x * (gam - I1(x)) for x in pts]
    return beta, max(abs(v) for v in vals)


def measure_lower(p):
    mp.dps = 20
    p = mpf(p)
    d = mp.sqrt(2 * p)
    A = d ** p / (d * sin(d)) + 2 * nsum(lambda k: (-1) ** int(k) * (pi * k) ** p / (pi ** 2 * k ** 2 - d ** 2), [1, inf])
    B = 2 / d ** 2 + mp.tan(d / 2) / d
    return A / B


def remez_log(k0, m, tol):
    """error of best approximation of x^{2k0} log x on [0,1] by even polynomials of degree 2m"""
    N = m + 2
    xs = [sin(pi * j / (2 * (m + 1))) for j in range(N)]
    xs[0], xs[-1] = mpf(0), mpf(1)
    f = lambda x: x ** (2 * k0) * log(x) if x > 0 else mpf(0)
    xdf = lambda x: 2 * k0 * f(x) + x ** (2 * k0)
    E = None
    for it in range(60):
        A = matrix(N, N)
        b = matrix(N, 1)
        for i, x in enumerate(xs):
            t = x * x
            pw = mpf(1)
            for k in range(m + 1):
                A[i, k] = pw
                pw *= t
            A[i, m + 1] = (-1) ** i
            b[i] = f(x)
        sol = lu_solve(A, b)
        r = [sol[k] for k in range(m + 1)]
        E = sol[m + 1]

        def de(x):
            t = x * x
            s = mpf(0)
            for k in range(m, 0, -1):
                s = s * t + 2 * k * r[k]
            return xdf(x) - s * t

        # by Descartes' rule the derivative has exactly m zeros in (0,1): scan and bisect
        G = 60 * (m + 2)
        grid = [sin(pi / 2 * (mpf(j) / G) ** 2) for j in range(1, G)]
        val = [de(x) for x in grid]
        new = [mpf(0)]
        for a, c, va, vc in zip(grid[:-1], grid[1:], val[:-1], val[1:]):
            if va * vc < 0:
                lo, hi = a, c
                for _ in range(200):
                    mid = (lo + hi) / 2
                    if de(mid) * va > 0:
                        lo = mid
                    else:
                        hi = mid
                    if hi - lo < mpf(10) ** (-mp.dps + 8):
                        break
                new.append((lo + hi) / 2)
        assert len(new) == N - 1, (len(new), N)
        new.append(mpf(1))
        diff = max(abs(a - c) for a, c in zip(new, xs))
        xs = new
        if diff < tol:
            break
    return abs(E)


def even_integers():
    import eigen_identity as ei
    from scipy.special import gamma as G
    for k0 in (1, 2):
        mp.dps = 40
        ms = list(range(4, 21, 2))
        vals = [remez_log(k0, m, mpf(10) ** (-20)) * mpf(2 * m) ** (2 * k0) for m in ms]
        a, b = richardson(ms, vals)
        R = ei.R_fixed_point(2.0 * k0)[0]
        print("k=%d  dist(x^{2k}log|x|, E_1) (Remez) = %s  Gamma(2k)R(2k)/2 (eigenvalue identity) = %.11f" % (k0, mp.nstr(a, 14), G(2 * k0) * R / 2), flush=True)


def smooth_across_two():
    """P2: R(p) and the first alternation points through p = 2 (no special role of p = 2)."""
    import eigen_identity as ei
    from scipy.optimize import brentq
    ps = [1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3]
    rows = []
    for p in ps:
        R, it, t, u, sinv, g = ei.R_fixed_point(p)
        v = ei.R_fixed_point.v
        s = np.log(t)
        h = s[1] - s[0]
        phi = lambda y: y + 2 / np.pi * (np.sum(v * y / (t * t + y * y) * t) * h + np.pi * np.arctan(y / t[-1]))
        xs = [brentq(lambda y: phi(y) - np.pi * j, 1e-3, np.pi * j) for j in (1, 2, 3)]
        rows.append([R] + xs)
        print("p=%.1f R=%.10f x1=%.8f x2=%.8f x3=%.8f" % (p, R, *xs), flush=True)
    d = np.diff(np.array(rows), n=6, axis=0)
    print("sixth differences (R, x1, x2, x3):", d)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "smooth":
        smooth_across_two()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "even":
        even_integers()
        sys.exit()
    small_p()
    for p in ["0.05", "0.02", "0.01"]:
        be, su = trial_upper(p)
        print("p=%s  beta=m/2=%s  sup of trial error on grid=%s  lower bound from the measure=%s" % (p, mp.nstr(be, 10), mp.nstr(su, 10), mp.nstr(measure_lower(p), 10)), flush=True)
    even_integers()
