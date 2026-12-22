"""Numerical checks (evidence only, no part of a proof) of the steps of Section 3 of
blind_reconstruction_A.md.  The numbering is that of the report.

1. Formula (3.5) for [z_1..z_N, w]p with random p in V_Q, simple and multiple roots, N >= n.
2. |T_k/Q| <= 2^{k+1-n} M^{-k-1} exp(20 n/M^2) on |zeta| = M (step (ii) of Lemma 3.3).
3. (3.4): E exp(sum t_i s_i) <= exp(sum s_i/m + sum s_i^2/m^2), t uniform on the simplex, |s_i| <= m/2.
   The left side is computed from E (sum t_i s_i)^k / k! = h_k(s) (m-1)!/(m+k-1)!,
   h_k = complete homogeneous symmetric polynomial.
4. |Lambda_w(zeta)| <= (M^N/N!) exp(x/(N+1) + (x^2+4NM^2r^2)/(N+1)^2) (step (iii) of Lemma 3.3).
5. Case 1: the sum in (3.6) divided by its last term is <= 2 for x = n/20.
6. The logarithm of the right side of (3.6), with the parameters of Section 3.4, is negative whenever
   the conclusion of the case is violated.
7. The numerical constants of Section 3.4 (c = 1/20), in exact fractions where possible.
"""
import math
import random
from fractions import Fraction as F

import mpmath as mp

mp.mp.dps = 40
random.seed(7)


def rand_disc(R):
    return R * math.sqrt(random.random()) * mp.expjpi(2 * random.random())


def centred(k, s):
    """k points of a closed disc of radius s, shifted so that the mean is 0."""
    v = [rand_disc(s) for _ in range(k)]
    m = sum(v) / k
    return [x - m for x in v]


def poly_from_roots(roots):
    c = [mp.mpc(1)]
    for r in roots:
        new = [mp.mpc(0)] * (len(c) + 1)
        for j, a in enumerate(c):
            new[j + 1] += a
            new[j] -= r * a
        c = new
    return c


def circle(R, K):
    return [R * mp.expjpi(2 * mp.mpf(j) / K) for j in range(K)]


def L_w(f, nodes, R, K):
    """divided difference of f at the nodes (contour integral over |u| = R)."""
    s = mp.mpc(0)
    for u in circle(R, K):
        den = mp.mpc(1)
        for x in nodes:
            den *= u - x
        s += f(u) * u / den
    return s / K


def check_formula():
    worst = mp.mpf(0)
    for n, N, double in [(3, 3, False), (4, 5, False), (3, 6, True), (5, 5, True)]:
        if double:
            half = centred(n - 1, 1.0)
            mus = [half[0]] + half
            m = sum(mus) / n
            mus = [x - m for x in mus]
        else:
            mus = centred(n, 1.0)
        cs = [mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n)]

        def p(u):
            s = mp.mpc(0)
            for i, (c, mu) in enumerate(zip(cs, mus)):
                s += c * mp.exp(mu * u) * (u if (double and i == 0) else 1)
            return s

        def deriv(k):
            s = mp.mpc(0)
            for i, (c, mu) in enumerate(zip(cs, mus)):
                if double and i == 0:
                    s += c * (k * mu ** (k - 1) if k > 0 else 0)
                else:
                    s += c * mu ** k
            return s

        zs = centred(N, 0.6)
        w = rand_disc(1.5)
        M, R, K = 8, 6, 200
        lhs = L_w(p, zs + [w], R, K)
        q = poly_from_roots(mus)
        rhs = mp.mpc(0)
        for zeta in circle(M, K):
            Lam = L_w(lambda u: mp.exp(zeta * u), zs + [w], R, K)
            Qz = sum(q[j] * zeta ** j for j in range(n + 1))
            s = sum(deriv(k) * sum(q[j] * zeta ** (j - k - 1) for j in range(k + 1)) for k in range(n))
            rhs -= Lam * s / Qz * zeta
        rhs /= K
        err = abs(lhs - rhs) / abs(lhs)
        worst = max(worst, err)
        print(f"   n={n} N={N} double root={double}: |h|={mp.nstr(abs(lhs), 6)}, relative error {mp.nstr(err, 3)}")
    return worst


def check_Tk():
    worst = mp.mpf(0)
    for n in (1, 2, 5, 12, 40):
        for M in (8, 12, 20):
            for _ in range(4):
                mus = centred(n, 1.0)
                q = poly_from_roots(mus)
                for zeta in circle(M, 24):
                    Qz = abs(sum(q[j] * zeta ** j for j in range(n + 1)))
                    for k in range(n):
                        Tk = abs(sum(q[j] * zeta ** (j - k - 1) for j in range(k + 1)))
                        bound = mp.mpf(2) ** (k + 1 - n) * mp.mpf(M) ** (-k - 1) * mp.exp(mp.mpf(20 * n) / M ** 2)
                        worst = max(worst, Tk / Qz / bound)
    return worst


def dirichlet_exp(s, K=400):
    """E exp(sum t_i s_i), t uniform on the simplex with len(s) coordinates (complex s allowed)."""
    m = len(s)
    pw = [mp.mpc(1)] * m
    psum = [None]
    for _ in range(K):
        pw = [a * b for a, b in zip(pw, s)]
        psum.append(sum(pw))
    h = [mp.mpc(1)]
    total, fac = mp.mpc(1), mp.mpf(1)
    for k in range(1, K + 1):
        h.append(sum(psum[i] * h[k - i] for i in range(1, k + 1)) / k)
        fac /= m + k - 1
        total += h[k] * fac
    return total


def check_E2():
    worst = mp.mpf('-inf')
    for m in (1, 2, 3, 8, 25, 60):
        for kind in ("random", "extreme", "onesided"):
            for _ in range(3):
                if kind == "random":
                    s = [mp.mpf(random.uniform(-m / 2, m / 2)) for _ in range(m)]
                elif kind == "extreme":
                    s = [mp.mpf(random.choice([-1, 1])) * m / 2 for _ in range(m)]
                else:
                    s = [mp.mpf(random.uniform(0, m / 2)) for _ in range(m)]
                lhs = mp.log(mp.re(dirichlet_exp(s, K=160 + 6 * m)))
                worst = max(worst, lhs - sum(s) / m - sum(a * a for a in s) / m ** 2)
    return worst


def check_Lambda():
    worst = mp.mpf('-inf')
    for N, r in [(20, 0.3), (40, 1.0), (60, 1.5)]:
        for _ in range(3):
            M = mp.mpf(8)
            x = mp.mpf(N + 1) / 2
            rho = x / M
            if 4 * M * r > N + 1:
                continue
            zs = centred(N, r)
            w = rho * mp.expjpi(2 * random.random())
            for zeta in circle(M, 6):
                nodes = [zeta * w] + [zeta * z for z in zs]
                val = mp.log(abs(dirichlet_exp(nodes, K=260)))
                bound = x / (N + 1) + (x ** 2 + 4 * N * M ** 2 * mp.mpf(r) ** 2) / (N + 1) ** 2
                worst = max(worst, val - bound)
    return worst


def log_rhs(n, N, r, M, rho):
    """logarithm of the right side of (3.6); also returns whether the hypotheses of Lemma 3.3 hold."""
    x = M * rho
    ok = N >= n and M >= 8 and rho >= 4 * r * (1 - 1e-12) and x <= (N + 1) / 2 and 4 * M * r <= N + 1
    E = 4 * N * r * r / rho ** 2 + 20 * n / M ** 2 + x / (N + 1) + (4 * N * M * M * r * r + x * x) / (N + 1) ** 2
    logs = [math.lgamma(k + 1) - k * math.log(x) + (k + 1 - n) * math.log(2) for k in range(n)]
    top = max(logs)
    S = top + math.log(sum(math.exp(v - top) for v in logs))
    return N * math.log(x) - math.lgamma(N + 1) + E + S, ok


def check_sum_case1():
    worst = 0.0
    for n in list(range(1, 300)) + [500, 1000, 4000]:
        x = n / 20
        logs = [math.lgamma(k + 1) - k * math.log(x) + (k + 1 - n) * math.log(2) for k in range(n)]
        worst = max(worst, sum(math.exp(v - logs[-1]) for v in logs))
    return worst


def check_final():
    c = 1 / 20
    worst1 = worst2 = -1e18
    bad = 0
    for n in (1, 2, 3, 5, 10, 30, 100, 1000, 20000):
        for N in sorted({n, n + 1, n + 2, (3 * n) // 2, 2 * n}):
            if not n <= N <= 2 * n:
                continue
            for f in (1e-6, 1e-3, 0.1, 0.5, 0.9, 0.9999):
                r = f * min(n / 6400, (N - n + 1) / 1436)
                M = math.sqrt(n / r)
                v, ok = log_rhs(n, N, r, M, c * n / M)
                bad += not ok
                worst1 = max(worst1, v)
    for n in (1, 2, 3, 5, 10, 30, 100, 1000):
        for N in (2 * n + 1, 3 * n, 5 * n, 40 * n, 1000 * n):
            if N <= 2 * n:
                continue
            for f in (1e-6, 0.1, 0.5, 0.9999):
                r = f * N / 1000
                v, ok = log_rhs(n, N, r, 8.0, c * N / 8)
                bad += not ok
                worst2 = max(worst2, v)
    return worst1, worst2, bad


def check_constants():
    c = F(1, 20)
    tests = [
        8 / c ** 2 + 20 + 4 == 3224,
        c + c * c == F(525, 10000),
        16 / c ** 2 == 6400,
        F(1024, 10000) == 256 / c ** 2 / 1000 ** 2,
        F(20, 64) / 2 == F(15625, 100000),
        F(256, 1000 ** 2) <= F(3, 10000),
        F(1024, 10000) + F(15625, 100000) + F(3, 10000) <= F(26, 100),
        32 / c == 640,
        1 / (2 * c) == 10,
        (math.log(2) + 0.0525) / math.log(20) < 0.25,
        3224 / math.log(20) < 1077,
        359 * F(3, 4) / 1077 >= F(1, 4),
        1077 + 359 == 1436,
        math.e / 20 < 1 / 7,
        math.e / 20 * math.sqrt(10) * math.exp(0.26) < 0.56,
        0.56 * math.exp(0.0525) < 1,
    ]
    return sum(tests), len(tests)


if __name__ == "__main__":
    print("1. formula (3.5)")
    print("   worst relative error:", mp.nstr(check_formula(), 3))
    print("2. |T_k/Q| / bound, max (<= 1 expected):", mp.nstr(check_Tk(), 5))
    print("3. log E exp(sum t_i s_i) - bound (3.4), max (<= 0 expected):", mp.nstr(check_E2(), 5))
    print("4. log(|Lambda_w| N!/M^N) - bound, max (<= 0 expected):", mp.nstr(check_Lambda(), 5))
    print("5. sum in (3.6) / last term, Case 1, max (<= 2 expected): %.5f" % check_sum_case1())
    w1, w2, bad = check_final()
    print("6. log of the right side of (3.6), max: Case 1 %.4f, Case 2 %.4f (< 0 expected);"
          " violated hypotheses of Lemma 3.3: %d" % (w1, w2, bad))
    print("7. constants of Section 3.4: %d of %d relations confirmed" % check_constants())
