"""Evidence only (floating point): mu(p) from best polynomial approximation of |x|^p.

Remez algorithm for even polynomials of degree 2m on [-1,1], then Richardson
extrapolation of (2m)^p E_{2m}(p) in powers of 1/m^2.
Usage: python3 remez_mu.py p [mmax] [digits]
"""
import sys
from mpmath import mp, mpf, matrix, lu_solve, sin, cos, pi, gamma


def remez(p, m, tol):
    # even polynomial sum r_k x^(2k), alternation points 0 = x_0 < ... < x_{m+1} = 1
    N = m + 2
    xs = [sin(pi * j / (2 * (m + 1))) for j in range(N)]
    xs[0], xs[-1] = mpf(0), mpf(1)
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
            b[i] = x ** p if x > 0 else mpf(0)
        sol = lu_solve(A, b)
        r = [sol[k] for k in range(m + 1)]
        E = sol[m + 1]

        def e(x):
            t = x * x
            s = mpf(0)
            for c in reversed(r):
                s = s * t + c
            return x ** p - s

        def de(x):
            # x e'(x)
            t = x * x
            s = mpf(0)
            for k in range(m, 0, -1):
                s = s * t + 2 * k * r[k]
            return p * x ** p - s * t

        new = [mpf(0)]
        ok = True
        for i in range(1, N - 1):
            # zero of the derivative around xs[i], bracket by geometric search
            sg = (-1) ** i * (1 if E > 0 else -1)
            f = lambda x: sg * de(x)
            lo, hi = xs[i], xs[i]
            if f(xs[i]) > 0:
                step = (xs[i + 1] - xs[i]) / 16
                while f(hi) > 0 and hi + step <= xs[i + 1]:
                    lo = hi
                    hi = hi + step
            else:
                a = xs[i - 1] if i > 1 else xs[i] * mpf(10) ** (-40)
                while f(lo) < 0:
                    hi = lo
                    lo = lo - (lo - a) / 16 if i > 1 else lo * mpf("0.8")
                    if lo - a < (xs[i] - a) * mpf("1e-6"):
                        break
            for _ in range(200):
                mid = (lo + hi) / 2
                if f(mid) > 0:
                    lo = mid
                else:
                    hi = mid
                if hi - lo < mpf(10) ** (-mp.dps + 8):
                    break
            new.append((lo + hi) / 2)
        new.append(mpf(1))
        diff = max(abs(a - b) for a, b in zip(new, xs))
        xs = new
        if diff < tol:
            break
    vals = [abs(e(x)) for x in xs]
    return abs(E), max(vals) - min(vals), xs


def richardson(ms, vals):
    # assume vals = mu + c1/m^2 + c2/m^4 + ...
    n = len(ms)
    T = [list(vals)]
    for j in range(1, n):
        row = []
        for i in range(n - j):
            a, b = mpf(ms[i]) ** 2, mpf(ms[i + j]) ** 2
            row.append((b * T[j - 1][i + 1] - a * T[j - 1][i]) / (b - a))
        T.append(row)
    return T[-1][0], T[-2][-1]


def mu(p, mmax=20, digits=40, mmin=4):
    mp.dps = digits
    p = mpf(p)
    ms = list(range(mmin, mmax + 1, 2))
    vals = []
    for m in ms:
        E, spread, _ = remez(p, m, mpf(10) ** (-digits // 2))
        vals.append(E * mpf(2 * m) ** p)
    return richardson(ms, vals)


if __name__ == "__main__":
    p = sys.argv[1]
    mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    dg = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    a, b = mu(p, mmax, dg)
    print(p, mp.nstr(a, 18), mp.nstr(b, 18))
