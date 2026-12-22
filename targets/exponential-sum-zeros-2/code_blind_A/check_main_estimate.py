"""Numerical checks (evidence only) of the ingredients of the proof of Theorem 1 in
blind_reconstruction_A.md, Section 4.

1. Identity (4.3): for p in V_Q and any nodes z_1..z_N, w with N >= n,
   [z_1..z_N, w]p = - sum_{k<n} p^{(k)}(0) (1/2 pi i) oint_{|zeta|=M} Lambda_w(zeta) T_k(zeta)/Q(zeta) dzeta,
   Lambda_w(zeta) = [z_1..z_N, w] e^{zeta .},  T_k = negative-power part of Q(zeta) zeta^{-k-1}.
2. Bound (4.4): |T_k/Q| <= 2^{k+1-n} M^{-k-1} exp(20 n/M^2) on |zeta| = M, centred roots |mu| <= 2, M >= 8.
3. Lemma D: E exp(<t,s>) <= exp(sum s_i^2/(N+1)^2), t uniform on the simplex, sum s_i = 0, |s_i| <= (N+1)/2.
4. Lemma S: sum_{k<n} k! x^{-k} 2^{k+1-n} <= 5 (n-1)! x^{1-n}, x = cn, c <= 1/(2e).
"""
import math
import random
import mpmath as mp
import numpy as np

mp.mp.dps = 40
random.seed(7)
rng = np.random.default_rng(7)


def rand_disc(R):
    r = R * math.sqrt(random.random())
    return mp.mpc(r * mp.expjpi(2 * random.random()))


def centred(k, R):
    v = [rand_disc(R / 2) for _ in range(k)]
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
    return c  # c[j] coefficient of zeta^j, monic


def circle(R, K):
    return [R * mp.expjpi(2 * mp.mpf(j) / K) for j in range(K)]


def divdiff_contour(f, nodes, R, K):
    """[nodes] f = (1/2 pi i) oint f(u)/prod(u - x) du on |u| = R."""
    s = mp.mpc(0)
    for u in circle(R, K):
        den = mp.mpc(1)
        for x in nodes:
            den *= (u - x)
        s += f(u) * u / den
    return s / K


def check_identity():
    worst = 0
    for trial in range(3):
        n = random.choice([3, 4, 5])
        N = n + random.choice([0, 1, 3])
        mus = centred(n, 2.0)
        cs = [mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n)]
        zs = centred(N, 1.2)
        w = rand_disc(1.5)
        M, R, K = 8, 6, 240
        p = lambda u: sum(c * mp.exp(m * u) for c, m in zip(cs, mus))
        lhs = divdiff_contour(p, zs + [w], R, K)
        q = poly_from_roots(mus)
        a = [sum(c * m ** k for c, m in zip(cs, mus)) for k in range(n)]
        rhs = mp.mpc(0)
        for zeta in circle(M, K):
            Lam = divdiff_contour(lambda u: mp.exp(zeta * u), zs + [w], R, K)
            Qz = sum(q[j] * zeta ** j for j in range(n + 1))
            s = mp.mpc(0)
            for k in range(n):
                Tk = sum(q[j] * zeta ** (j - k - 1) for j in range(k + 1))
                s += a[k] * Tk
            rhs += Lam * s / Qz * zeta
        rhs = -rhs / K
        err = abs(lhs - rhs) / abs(lhs)
        worst = max(worst, err)
        print(f"  identity n={n} N={N}: |lhs|={mp.nstr(abs(lhs), 5)} rel.err={mp.nstr(err, 3)}")
    return worst


def check_Tk_bound():
    worst = 0
    for n in (2, 5, 12, 40):
        for M in (8, 12, 20):
            for _ in range(5):
                mus = centred(n, 2.0)
                q = poly_from_roots(mus)
                for zeta in circle(M, 60):
                    Qz = sum(q[j] * zeta ** j for j in range(n + 1))
                    for k in range(n):
                        Tk = sum(q[j] * zeta ** (j - k - 1) for j in range(k + 1))
                        ratio = abs(Tk / Qz) / (mp.mpf(2) ** (k + 1 - n) * mp.mpf(M) ** (-k - 1)
                                               * mp.exp(20 * mp.mpf(n) / M ** 2))
                        worst = max(worst, float(ratio))
    return worst


def check_dirichlet():
    worst = -1e9
    for N in (1, 3, 10, 50, 200):
        for scale in (0.1, 0.3, 0.5):
            for _ in range(5):
                s = rng.standard_normal(N + 1)
                s -= s.mean()
                s *= scale * (N + 1) / np.abs(s).max()
                E = rng.exponential(size=(200000 // (N + 1) + 2000, N + 1))
                t = E / E.sum(axis=1, keepdims=True)
                lhs = math.log(np.exp(t @ s).mean())
                worst = max(worst, lhs - (s ** 2).sum() / (N + 1) ** 2)
    return worst


def check_sum_lemma():
    worst = 0
    for c in (0.05, 0.1, 1 / (2 * math.e)):
        for n in list(range(1, 200)) + [500, 1000, 3000]:
            x = c * n
            logs = [math.lgamma(k + 1) - k * math.log(x) + (k + 1 - n) * math.log(2) for k in range(n)]
            last = logs[-1]
            K = sum(math.exp(v - last) for v in logs)
            worst = max(worst, K)
    return worst


if __name__ == "__main__":
    print("1. identity, worst relative error:", mp.nstr(check_identity(), 3))
    print("2. |T_k/Q| / bound, max (must be <= 1): %.4f" % check_Tk_bound())
    print("3. log E exp<t,s> - sum s^2/(N+1)^2, max (Monte Carlo, must be <= noise): %.4f" % check_dirichlet())
    print("4. sum lemma: max of sum/last term (must be <= 5): %.4f" % check_sum_lemma())
