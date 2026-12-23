"""Curated by Paata Ivanisvili
Audit of N186, Lemma 3.4 (inequality (3.2)) and (R2) for the regular rule T_* of Proposition 3.3, beta = 0 and 1, random stopping rules, exact laws.
Printed: the smallest C with M_k(y) <= C M_n(p) + exp(C(1+n D(p||y))) (M_k(y) - M_n(y)) for all k <= n, |theta(p)-theta(y)| <= 2 k^(-1/2) on a grid
that is dense at both end points (p = 0 and p = 1 included), and the largest quotient M_n(x)/M_n(p) for |x-p| <= 2 Delta_n(p); J = 5, 7, 9 scales."""
import numpy as np
from scipy.stats import binom, hypergeom
from scipy.special import expit
rng = np.random.default_rng(34); gamma = 1.6
P = np.concatenate([[0.0], expit(np.linspace(-8, 8, 65)), [1.0]]); th = np.arcsin(np.sqrt(P)); v = P * (1 - P)


def D(p, y):
    with np.errstate(divide='ignore', invalid='ignore'):
        return np.where(p > 0, p * np.log(p / y), 0) + np.where(p < 1, (1 - p) * np.log((1 - p) / (1 - y)), 0)


def survival(J, beta, H):
    kind = rng.integers(0, 5); y0 = rng.choice([rng.uniform(.03, .97), 10 ** rng.uniform(-2.5, -.3), 1 - 10 ** rng.uniform(-2.5, -.3)]); w = rng.uniform(.2, 2.8, J + 1); cur = np.ones(2); R = []
    for j in range(J + 1):
        n = 2 ** j; s = np.sqrt(n) * (np.arcsin(np.sqrt(np.arange(n + 1) / n)) - np.arcsin(np.sqrt(y0)))
        stop = [abs(s) > w[j], s > w[j] - 1, (rng.random(n + 1) < .9) if j in (3, 6) else np.zeros(n + 1, bool), abs(s) > np.sqrt(np.log(3 + j)), rng.random(n + 1) < .35][kind]
        cur = cur * np.where(stop, 0.0, 1.0) * (2.0 ** -beta if j else 1); R.append(binom.pmf(np.arange(n + 1), n, P[:, None]) @ cur)
        if j < J: cur = H[j] @ cur
    return np.array(R)


for beta in (0, 1):
    for J, reps in ((5, 150), (7, 80), (9, 25)):
        H = [hypergeom.pmf(np.arange(2 ** j + 1)[None], 2 ** (j + 1), np.arange(2 ** (j + 1) + 1)[:, None], 2 ** j) for j in range(J)]
        S = np.array([(P ** 2 ** j + (1 - P) ** 2 ** j) * 2.0 ** (-beta * j) for j in range(J + 1)]); g = 2.0 ** (-gamma * np.arange(J + 1)); worst, quot = 0, 0
        for _ in range(reps):
            R = (survival(J, beta, H) + S) / 2
            M = np.array([(1 - 2 ** -gamma) * sum(g[i] * R[j - i] for i in range(j + 1)) + 2 ** (-gamma * (j + 1)) for j in range(J + 1)])
            for j in range(J + 1):
                close = abs(P[:, None] - P[None]) <= 2 * np.maximum(2.0 ** -j, np.sqrt(v / 2 ** j)); quot = max(quot, np.where(close, M[j][:, None] / M[j][None], 0).max())
            for a in range(J + 1):
                for b in range(a, J + 1):
                    for iy in range(1, len(P) - 1):
                        ok = abs(th - th[iy]) <= 2 * 2 ** (-a / 2); d = D(P[ok], P[iy]); Mn = M[b][ok]; A = M[a][iy]; loss = A - M[b][iy]; lo = np.zeros(len(d)); hi = np.full(len(d), 60.0)
                        for _ in range(22):
                            c = (lo + hi) / 2; good = c * Mn + np.exp(np.minimum(c * (1 + 2 ** b * d), 600)) * loss >= A; hi = np.where(good, c, hi); lo = np.where(good, lo, c)
                        worst = max(worst, hi.max())
        print(f'beta={beta} J={J}: smallest C in (3.2) {worst:.3f}   largest quotient in (R2), A = 2: {quot:.2f}', flush=True)
