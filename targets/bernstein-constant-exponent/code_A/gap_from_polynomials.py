# Curated by Paata Ivanisvili
"""EVIDENCE ONLY (floating point).  Independent values of R(p) = pi mu(p)/(Gamma(p)|sin(pi p/2)|) from best polynomial approximation of
t^{p/2} on [0,1] (Remez exchange, Chebyshev basis, 40 digits), degrees m in a list, extrapolated in powers of 1/m^2; then 3^p (R - lambda).
No use is made of the entire-function problem or of the structure theorem.
Usage: python3 gap_from_polynomials.py p m1 m2 ...
"""
import sys
from mpmath import mp, mpf, matrix, lu_solve, cos, sin, pi, gamma, asin, sqrt
from distance import lam

mp.dps = 40


def clen(c, y):
    b1 = b2 = mpf(0)
    for a in reversed(c[1:]):
        b1, b2 = 2 * y * b1 - b2 + a, b1
    return y * b1 - b2 + c[0]


def remez(al, m, tol=mpf(10) ** (-18)):
    th = [pi * j / (m + 1) for j in range(m + 2)]          # t = sin^2(th/2), 2t-1 = -cos th
    f = lambda q: sin(q / 2) ** (2 * al) if q > 0 else mpf(0)
    for it in range(40):
        A = matrix(m + 2, m + 2)
        b = matrix(m + 2, 1)
        for i, q in enumerate(th):
            y = -cos(q)
            t0, t1 = mpf(1), y
            for k in range(m + 1):
                A[i, k] = t0
                t0, t1 = t1, 2 * y * t1 - t0
            A[i, m + 1] = (-1) ** i
            b[i] = f(q)
        s = lu_solve(A, b)
        c = [s[k] for k in range(m + 1)]
        err = lambda q: clen(c, -cos(q)) - f(q)
        new = [mpf(0)]
        for i in range(1, m + 1):                          # parabolic refinement of the interior extrema
            q = th[i]
            h = (th[i + 1] - th[i - 1]) / 8
            sg = 1 if err(q) > 0 else -1
            for _ in range(60):
                e0, e1, e2 = sg * err(q - h), sg * err(q), sg * err(q + h)
                if e1 >= e0 and e1 >= e2:
                    q += h * (e0 - e2) / (2 * (e0 - 2 * e1 + e2))
                    h /= 8
                    if h < mpf(10) ** (-13):
                        break
                else:
                    q += h if e2 > e0 else -h
            new.append(q)
        new.append(pi)
        v = [abs(err(q)) for q in new]
        th = new
        if max(v) - min(v) < tol * max(v):
            break
    return abs(s[m + 1])


if __name__ == "__main__":
    p = mpf(sys.argv[1])
    ms = [int(a) for a in sys.argv[2:]]
    val = [(2 * mpf(m)) ** p * remez(p / 2, m) for m in ms]
    l = lam(p, 36)
    for n in (len(ms) - 1, len(ms)):
        mm, vv = ms[-n:], val[-n:]
        A = matrix(n, n)
        for i, m in enumerate(mm):
            for j in range(n):
                A[i, j] = mpf(1) / mpf(m) ** (2 * j)
        x = lu_solve(A, matrix(vv))
        R = pi * x[0] / (gamma(p) * abs(sin(pi * p / 2)))
        print(f"p={mp.nstr(p,4)}, degrees {mm}: R={mp.nstr(R, 13)}, lambda={mp.nstr(l, 13)}, 3^p(R-lambda)={mp.nstr((R - l) * 3 ** p, 7)}", flush=True)
