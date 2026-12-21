# Curated by Paata Ivanisvili
"""EVIDENCE ONLY (floating point, about 60 digits).  Independent computation of R(p) = pi mu(p)/(Gamma(p)|sin(pi p/2)|) = 2 dist(F_p, B),
F_p(x) = p int_1^inf t^{-p-1} cos(tx) dt.  No use is made of the structure theorem of N155.

Approximants: G(x) = E cos x + sum_{n=0}^{N} c_n j_{2n}(x)  (spherical Bessel functions = Fourier transforms of the Legendre polynomials P_{2n} on [-1,1]).
The coefficients and E are determined by  F_p - G = (-1)^j E  at 0 = x_0 < x_1 < ... < x_{N+1},  x_j (j >= 1) critical points of F_p - G.
Check (de la Vallee Poussin principle, Lemma A of the audited file): with e_- = min_j |(F_p-G)(x_j)| over ALL alternation points and e_+ = sup |F_p - G|
one has  2 e_- <= R(p) <= 2 e_+ .  Both are evaluated on the first J alternation points (J printed) - beyond them both tend to E.
"""
import os
import sys
import math
from flint import arb, acb, arb_mat, ctx

ctx.prec = int(os.environ.get("PREC", "260"))


def F(p, x):
    """F_p(x) = p Re E_{p+1}(-ix); extra working precision against the cancellation e^{|x|} in the power series"""
    if x == 0:
        return arb(1)
    old = ctx.prec
    ctx.prec = old + int(3 * float(x)) + 40
    v = (acb(0, -x).expint(acb(p) + 1) * p).real
    ctx.prec = old
    return +v


def bess(x, M):
    """spherical Bessel j_0..j_M at x > 0 by backward recurrence (Miller), with guard digits"""
    start = M + int(1.6 * float(x)) + 120
    a, b = arb(0), arb(10) ** (-60)
    out = [None] * (M + 1)
    for n in range(start, -1, -1):
        # j_{n-1} = (2n+1)/x j_n - j_{n+1}
        if n <= M:
            out[n] = b
        a, b = b, ((2 * n + 1) / x * b - a)
        b = b.mid()
        a = a.mid()
    s0, s1 = x.sin() / x, x.sin() / x ** 2 - x.cos() / x
    f = s0 / out[0] if abs(float(s0)) > abs(float(s1)) else s1 / out[1]
    return [(f * v).mid() for v in out]


class Approx:
    def __init__(self, p, N):
        self.p, self.N = arb(p).mid(), N

    def D012(self, x):
        """D, D', D'' at x > 0"""
        p, N = self.p, self.N
        f = F(p, x).mid()
        co, si = x.cos().mid(), x.sin().mid()
        f1 = p * (f - co) / x
        f2 = ((p - 1) * f1 + p * si) / x
        j = bess(x, 2 * N + 1)
        d0, d1, d2 = f - self.E * co, f1 + self.E * si, f2 + self.E * co
        for n in range(N + 1):
            k = 2 * n
            v = j[k]
            v1 = k / x * v - j[k + 1]
            v2 = -2 / x * v1 - (1 - k * (k + 1) / x ** 2) * v
            c = self.c[n]
            d0 -= c * v
            d1 -= c * v1
            d2 -= c * v2
        return d0.mid(), d1.mid(), d2.mid()

    def solve(self, xs):
        n = self.N + 2
        A = arb_mat(n, n)
        b = arb_mat(n, 1)
        for i, x in enumerate(xs):
            if i == 0:
                A[0, 0] = 2
                A[0, 1] = 1
                b[0, 0] = 1
                continue
            j = bess(x, 2 * self.N + 1)
            A[i, 0] = x.cos().mid() + (-1) ** i
            for k in range(self.N + 1):
                A[i, k + 1] = j[2 * k]
            b[i, 0] = F(self.p, x).mid()
        s = A.solve(b, algorithm="approx") if True else A.solve(b)
        self.E = s[0, 0].mid()
        self.c = [s[k + 1, 0].mid() for k in range(self.N + 1)]

    def refine(self, x, it=60, tol=1e-32):
        for _ in range(it):
            d0, d1, d2 = self.D012(x)
            st = -d1 / d2
            cap = x * arb(0.3)
            if abs(float(st)) > float(cap):
                st = cap if float(st) > 0 else -cap
            x = (x + st).mid()
            if abs(float(st)) < tol * float(x):
                break
        return x

    def run(self, xs=None, verbose=False, tol=1e-30, maxit=40):
        pf = float(self.p)
        pi = arb.pi()
        if xs is None:
            if pf < 0.5:
                xs = [arb(0), (2 * self.p).sqrt().mid()] + [(pi * j + min(1.0, pf / (3.1416 * j))).mid() for j in range(1, self.N + 1)]
            else:                      # start: x + 2 arctan(x/p) = pi j (one Hankel-type mass at t = p)
                xs = [arb(0)]
                for j in range(1, self.N + 2):
                    a, b = 0.0, math.pi * j
                    for _ in range(60):
                        c = (a + b) / 2
                        a, b = (c, b) if c + 2 * math.atan(c / pf) < math.pi * j else (a, c)
                    xs.append(arb(a))
        for it in range(maxit):
            self.solve(xs)
            new = [arb(0)] + [self.refine(x) for x in xs[1:]]
            sh = max(abs(float((a - b) / a)) for a, b in zip(new[1:], xs[1:]))
            xs = new
            if verbose:
                print("   it", it, "E =", self.E.str(30, radius=False), "shift", sh, flush=True)
            if sh < tol:
                break
        self.xs = xs
        return 2 * self.E

    def spread(self, J):
        """relative deviation of |D| from E at the first J alternation points (and at 0)"""
        lo = hi = arb(0)
        x = None
        pi = arb.pi()
        prev = self.xs[-1]
        for j in range(1, J + 1):
            x = self.xs[j] if j < len(self.xs) else self.refine((prev + pi).mid())
            prev = x
            d0 = self.D012(x)[0]
            r = (d0 * (-1) ** j / self.E - 1).mid()
            if float(r) < float(lo):
                lo = r
            if float(r) > float(hi):
                hi = r
        return float(lo), float(hi)


def lam(p, N):
    """top eigenvalue lambda(p) (Laguerre matrix, power iteration)"""
    p = arb(p)
    r = [arb(1)]
    for i in range(N):
        r.append(r[-1] * (p + 1 + i) / (i + 1))
    r = [v.sqrt() for v in r]
    q = [1 / (2 * p + 1)]
    for m in range(1, 2 * N):
        q.append(q[-1] * m / (2 * p + 1 + m))
    M = arb_mat(N, N, [(2 * p * r[i] * r[j] * q[i + j]).mid() for i in range(N) for j in range(N)])
    v = arb_mat(N, 1, [arb(1) if i == 0 else arb(0) for i in range(N)])
    old = arb(0)
    for it in range(4000):
        w = M * v
        nn = sum((w[i, 0] ** 2 for i in range(N)), arb(0)).sqrt().mid()
        v = arb_mat(N, 1, [(w[i, 0] / nn).mid() for i in range(N)])
        if abs(float((nn - old) / nn)) < 1e-60:
            break
        old = nn
    return nn


if __name__ == "__main__":
    N = int(sys.argv[1])
    for a in sys.argv[2:]:
        A = Approx(arb(a), N)
        R = A.run(verbose=False)
        lo, hi = A.spread(3 * N)
        p = arb(a)
        mu = (R * p.gamma() * (arb.pi() * p / 2).sin() / arb.pi())
        print(f"p={a} N={N}: R={R.str(34, radius=False)} mu={mu.str(34, radius=False)} spread[{lo:.1e},{hi:.1e}] last c: {float(A.c[-1]):.1e}", flush=True)
