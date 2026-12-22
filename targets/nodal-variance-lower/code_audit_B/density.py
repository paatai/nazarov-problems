# Curated by Paata Ivanisvili
"""Scales used in Sections 4, 7 and 8: number of saddles with |f(p)| <= eps, sum of the squared correlations
E(eps) = sum over p != q in T_+ of P_n(p.q)^2, compared with eps n^2 and eps^2 n^3; smallest distances in T."""
import sys
import numpy as np
from numpy.polynomial import legendre
from charts import Atlas, Fast

EPS = (0.2, 0.1, 0.05, 0.025)


def main(n, k, seed):
    rng = np.random.default_rng(seed)
    At = Atlas(n)
    cnt = {e: [] for e in EPS}; en = {e: [] for e in EPS}; far = {e: [] for e in EPS}; dmin = {e: [] for e in EPS}
    tot = []
    for _ in range(k):
        Q = Fast(At, At.S.random(rng))
        cr = Q.crit(0.6)
        s = (cr['typ'] == 0) & (cr['x'][:, 2] > 0)
        assert (cr['typ'] != 0).sum() - (cr['typ'] == 0).sum() == 2
        x, v = cr['x'][s], np.abs(cr['v'][s])
        tot.append(2 * len(v))
        for e in EPS:
            y = x[v <= e]
            c = np.clip(y @ y.T, -1, 1)
            K2 = legendre.legval(c, [0] * n + [1]) ** 2
            np.fill_diagonal(K2, 0)
            d = np.arccos(np.minimum(np.abs(c), 1)) * At.S.nu
            np.fill_diagonal(d, 9e9)
            cnt[e].append(len(y)); en[e].append(K2.sum()); far[e].append(K2[d >= 1].sum())
            dmin[e].append(d.min() if len(y) > 1 else 9e9)
    print("n=%d, %d samples, saddles/n^2 = %.3f" % (n, k, np.mean(tot) / n ** 2))
    for e in EPS:
        m = np.mean(cnt[e])
        print("  eps=%.3f: E#T_+ = %7.1f, #T_+/(eps n^2) = %.4f, E(eps) = %8.2f, E/(eps^2 n^3) = %.4f (pairs at distance >=1: %.4f), "
              "m(m-1)/(2n+1) = %8.2f, smallest distance (median) %.3f, eps^(1/3) = %.3f" % (
                  e, m, m / (e * n * n), np.mean(en[e]), np.mean(en[e]) / (e * e * n ** 3), np.mean(far[e]) / (e * e * n ** 3),
                  np.mean([a * (a - 1) for a in cnt[e]]) / (2 * n + 1), np.median(dmin[e]), e ** (1 / 3)), flush=True)


if __name__ == "__main__":
    for n, k in ((20, 40), (40, 16), (80, 6)):
        main(n, k, 7)
