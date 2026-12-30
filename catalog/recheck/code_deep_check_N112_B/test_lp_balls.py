# Curated by Paata Ivanisvili
"""Numerical sanity test (Monte Carlo, floating point) of general inequalities of Sections 2, 13, 14, 22, 24 on l_p balls of R^n, 1<=p<=infinity.
By symmetry these bodies are in the covariance position and in the balanced position at the same time (E_mu XX^T=Id).
Tested: H_f<=a, a<=p(K)+..., b>=1, Var Q<=V_r, |T_4|^2 and |kappa_4|^2 bounds, the identity A2=2n/(n+2)+u, the heat-dissipation bound for |T_4|^2
with the true moments, the slice inequality for the third slice with K_o, tilted covariance bounds."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from math import lgamma, log, exp, pi, sqrt
rng = np.random.default_rng(7)


def sample(p, n, N):
    if p == np.inf:
        return rng.uniform(-1, 1, (N, n))
    g = rng.gamma(1 / p, 1, (N, n)) ** (1 / p) * rng.choice([-1, 1], (N, n))
    e = rng.exponential(1, N)
    return g / ((np.abs(g) ** p).sum(1) + e)[:, None] ** (1 / p)


def logA(p, n):
    lk = n / 2 * log(pi) - lgamma(1 + n / 2)
    if p == np.inf:
        return n * log(2) - lk
    return n * (log(2) + lgamma(1 + 1 / p)) - lgamma(1 + n / p) - lk


def hsq(p, n, N=20000):
    G = rng.normal(size=(N, n)); G /= np.linalg.norm(G, axis=1)[:, None]
    q = np.inf if p == 1 else (1 if p == np.inf else p / (p - 1))
    return (np.linalg.norm(G, ord=q, axis=1) ** 2).mean()


print("   p    n   a/n    H_f/a  p/a   a<=p+..  b-1    VarQ/bound  |k4|^2/n  |T4|^2/n  |T4|^2/heat bound  t3/slice bound  tilt cov")
for n in (20, 90, 116, 248):
    N = int(4e7 / n / 25)
    for p in (1, 1.3, 1.7, 2.5, 4, np.inf):
        x = sample(p, n, N)
        s2 = (x ** 2).mean() * (n + 2)                       # C_K = s2 Id
        la = logA(p, n) - n / 2 * log(s2)                    # after scaling to C_K=Id
        a = -la
        Y = x * sqrt((n + 2) / s2); Q = (Y ** 2).sum(1) / n; R = np.sqrt(Q)
        bst = (1 / R).mean(); b = bst * (n - 1) / n * sqrt((n + 2) / n)
        wt = 1 / R / bst
        X = Y / R[:, None]
        # H_f = E_mu log f, f = rho^{n-1}/I ; rho(theta) in the scaled body: 1/|theta|_p * scale
        th = X / sqrt(n)
        pn = np.abs(th).max(1) if p == np.inf else (np.abs(th) ** p).sum(1) ** (1 / p)
        lr = -np.log(pn) - .5 * log(s2)
        Hf = (wt * (n - 1) * lr).mean() - (log(b) + la)
        pK = n / 2 * log(hsq(p, n) / s2) - la
        ok1 = a <= pK + n / 2 * log(1 + 2.895 * pK / (3 * n)) + 1e-6
        eta = (n + 3) * (n + 4) / ((n + 1) * (n + 2)); Vr = (1 + 8 / n) / eta - 1
        # fourth cumulant of the whitened uniform law (coordinates exchangeable, sign symmetric)
        m4, m22 = (Y ** 4).mean(), ((Q * n) ** 2 - (Y ** 4).sum(1)).mean() / (n * (n - 1))
        k4 = n * (m4 - 3) ** 2 + 3 * n * (n - 1) * (m22 - 1) ** 2
        M4 = (wt[:, None] * X ** 4).mean(); M22 = (wt * (n ** 2 - (X ** 4).sum(1))).mean() / (n * (n - 1))
        d4 = n * (n + 2) * (n + 4) * (n + 6)
        NN = ((105 * n + 9 * n * (n - 1)) / d4 - 9 / (n + 2) ** 2) * d4 / 24         # |STF(sum e_i^4)|^2
        T4 = (M4 - 3 * M22) * NN ** .5; X4 = T4 ** 2
        P3 = (X ** 3 - 3 * n / (n + 2) * X)
        t3 = (wt * (P3 ** 2).sum(1)).mean() / NN
        om = n * ((wt[:, None] * P3 * X).mean()) ** 2 / NN
        X2 = X ** 2; di = X2 - n / (n + 2)
        P2n = (di ** 2).sum(1) - 4 / (n + 2) * (di * X2).sum(1) + 4 / (n + 2) ** 2 * n ** 2     # |diag(di)-2XX'/(n+2)|^2
        t2 = (wt * P2n).mean() / NN
        u = t2 - 2 * n / (n + 2)
        # heat bound with true initial values t3,t2,1,1 and projection om
        xs = (np.arange(4000) + .5) / 4000
        mu = lambda i: i + 2 * i * (i - 1) / n
        y = 0
        for i, Ai in enumerate((1, 1, t2, t3)):
            pr = np.prod([j * j for j in range(i + 1, 4)]) if i < 3 else 1
            S = sum(xs ** mu(j) / np.prod([mu(l) - mu(j) for l in range(i, 4) if l != j]) for j in range(i, 4))
            y = y + pr * S * Ai
        D = xs ** (-3 - 8 / n) * y - xs * om
        hb = 2 * Hf / ((1 + 2 / n) ** 2 * np.mean(1 / D))
        # slice: t3 <= 9 K_o t2/(1 - K_o*1.4/n + 9K_o/n) approximately with radial weight 1 (R close to 1)
        g = 3.3 / n; b1 = 1.00707
        ks = np.linspace(1, 9, 80001); H = ks / (1 + g * ks)
        Ke = ks[np.argmax(g * ks ** 2 / (1 + g * ks) > b1 ** 2 * (1 + g * b1 - g * H) / (b1 + H + g * b1 ** 2))]; Ko = (Ke + b1) / (1 + g * Ke)
        rad = ((3.3 * R - 1 / R) / 2) ** 2
        lhs = (wt * (1 - Ko / n * rad) * (P3 ** 2).sum(1)).mean() / NN
        rhs = 9 * Ko * (wt / Q * (P2n - (P3 ** 2).sum(1) / n)).mean() / NN
        Om = np.exp(1.65 * (1 - Q)); tc = (Om[:, None] * Y ** 2).mean() / Om.mean()
        print("%5s %4d  %.4f  %.3f  %.3f  %s   %.4f  %.3f       %6.3f    %6.3f     %.4f              %.4f         %.4f" % (p, n, a / n, Hf / a if a > 1e-3 else 0, pK / a if a > 1e-3 else 0, ok1, b - 1, Q.var() / Vr, k4 / n, X4 / n, X4 / hb, lhs / rhs, tc))
        assert Hf <= a * 1.02 + .02 and b > .999 and Q.var() <= Vr and k4 / n < 28.223 and X4 <= hb * 1.02 + 1e-3 and lhs <= rhs and ok1
print("all tested inequalities hold")
