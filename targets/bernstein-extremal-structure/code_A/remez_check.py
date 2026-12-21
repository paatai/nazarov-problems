# Curated by Paata Ivanisvili
"""Independent check (EVIDENCE ONLY): best approximation of t^alpha on [0,1], alpha = p/2, by polynomials of degree m
(Remez exchange, multiprecision), the scaled errors (2m)^p E_{2m}(p) and their Richardson limit mu(p);
and the Zolotarev-type polynomials of Section 7 of the report (prescribed error e > E_{2m-2}, m+1 alternation points,
leading coefficient of sign sigma (-1)^m).
Usage: python3 remez_check.py p
"""
import sys
from mpmath import mp, mpf, matrix, lu_solve, cos, pi, sin, richardson

mp.dps = 40


def cheb(k, t):
    return mp.chebyt(k, 2 * t - 1)


def remez(alpha, m, lead=None, iters=60):
    """best approximation of t^alpha - lead*t^(m+1) by polynomials of degree m; m+2 reference points."""
    f = (lambda t: t ** alpha if t > 0 else mpf(0)) if lead is None else (lambda t: (t ** alpha if t > 0 else mpf(0)) - lead * t ** (m + 1))
    ref = [(1 - cos(pi * j / (m + 1))) / 2 for j in range(m + 2)]
    for it in range(iters):
        A = matrix(m + 2, m + 2)
        b = matrix(m + 2, 1)
        for i, t in enumerate(ref):
            for k in range(m + 1):
                A[i, k] = cheb(k, t)
            A[i, m + 1] = (-1) ** i
            b[i] = f(t)
        c = lu_solve(A, b)
        E = c[m + 1]
        err = lambda t: sum(c[k] * cheb(k, t) for k in range(m + 1)) - f(t)
        # new extrema: search in the variable th, t = sin(th/2)^2, between neighbouring reference points
        new = [mpf(0)]
        th = [2 * mp.asin(mp.sqrt(r)) for r in ref]
        for i in range(1, m + 1):
            lo, hi = th[i - 1], th[i + 1]
            sg = 1 if err(ref[i]) > 0 else -1
            g = lambda q: sg * err(sin(q / 2) ** 2)
            # golden section on a bracket around the maximum found on a coarse grid
            N = 16
            qs = [lo + (hi - lo) * j / N for j in range(N + 1)]
            vals = [g(q) for q in qs]
            j = max(range(N + 1), key=lambda i_: vals[i_])
            a_, b_ = qs[max(j - 1, 0)], qs[min(j + 1, N)]
            for _ in range(50):
                m1, m2 = a_ + (b_ - a_) / 3, b_ - (b_ - a_) / 3
                if g(m1) < g(m2):
                    a_ = m1
                else:
                    b_ = m2
            new.append(sin((a_ + b_) / 4) ** 2)
        new.append(mpf(1))
        vals = [abs(err(t)) for t in new]
        ref = new
        if max(vals) - min(vals) < mpf(10) ** (-17) * max(vals):
            break
    return abs(E), ref, c, err


if __name__ == "__main__":
    p = mpf(sys.argv[1])
    al = p / 2
    ms = [4, 6, 8, 12, 16]
    val = []
    for m in ms:
        if m <= al:
            continue
        E, ref, c, err = remez(al, m)
        val.append((m, (2 * m) ** p * E))
        s0 = 1 if err(mpf(0)) > 0 else -1
        print(f"m={m}: (2m)^p E_2m = {mp.nstr(val[-1][1], 18)}, sign at 0: {s0} (sigma={(-1)**int(al)})", flush=True)
    # fit mu + a/m^2 + b/m^4 + ... through all points
    n = len(val)
    A = matrix(n, n)
    b = matrix(n, 1)
    for i, (m, v) in enumerate(val):
        for j in range(n):
            A[i, j] = mpf(1) / mpf(m) ** (2 * j)
        b[i] = v
    x = lu_solve(A, b)
    print(f"p={mp.nstr(p,6)}: extrapolated mu(p) = {mp.nstr(x[0], 14)};  mu/|sin(pi p/2)| = {mp.nstr(x[0]/abs(sin(pi*p/2)), 14)}")
