# Curated by Paata Ivanisvili
"""Evidence only.  The explicit constant S_N = E exp(-2N I(omega)) of Section 3 of the report:
closed formula against simulation for N = 2, 3, 4, and the limit (1/N)log S_N - log N -> log(2 pi) - 1.
Also the lower bound of Lemma 5(a) (zeros restricted to |z|^2 <= 4N) and Lemma 5(b),(c) for a few N."""
import mpmath as mp
import numpy as np

mp.mp.dps = 40


def log_h(N, k, cut):
    """h_k with the outer integral over N < x < cut*N (cut = inf: whole plane, k <= N-2)."""
    m = N - 1 - k
    if cut == mp.inf:
        out = mp.mpf(N) ** (-m) / m
    else:
        out = mp.log(cut) if m == 0 else (mp.mpf(N) ** (-m) - (cut * mp.mpf(N)) ** (-m)) / m
    return mp.log(mp.pi * (mp.e ** N * mp.mpf(N) ** (-N) * mp.gammainc(k + 1, 0, N) + out))


def log_S(N, cut=mp.inf):
    n = N - 1
    return (sum(mp.loggamma(k + 1) for k in range(n + 1)) + mp.mpf(N) ** 2 / 2 + mp.loggamma(n + 1)
            - n * mp.log(mp.pi) + sum(log_h(N, k, cut) for k in range(n)))


rng = np.random.default_rng(3)
for N in (2, 3, 4):
    x, wx = np.polynomial.legendre.leggauss(160)
    t, wt = (x + 1) / 2 * N, wx * N / 4
    th = 2 * np.pi * np.arange(96) / 96
    z = (np.sqrt(t)[:, None] * np.exp(1j * th)).ravel()
    w = np.repeat(wt, 96) * 2 * np.pi / 96
    V = np.array([z ** k / np.sqrt(float(mp.factorial(k))) for k in range(N)])
    v = []
    for _ in range(30):
        Z = rng.normal(size=(4000, N)) + 1j * rng.normal(size=(4000, N))
        W = Z / np.linalg.norm(Z, axis=1, keepdims=True)
        v.append(np.mean(np.exp(-2 / np.pi * ((np.log(np.abs(W @ V)) - np.abs(z) ** 2 / 2) @ w))))
    print("N=%d  S_N: formula %.4f, simulation %.4f +- %.4f" % (N, float(mp.exp(log_S(N))), np.mean(v), np.std(v) / 30 ** .5))
for N in (50, 200, 800):
    print("N=%4d  (1/N)log S_N - log N = %s,  truncated version: %s,  limit %s" % (
        N, mp.nstr(log_S(N) / N - mp.log(N), 7), mp.nstr(log_S(N, 4) / N - mp.log(N), 7), mp.nstr(mp.log(2 * mp.pi) - 1, 7)))
for N in (20, 80, 320):
    h = [log_h(N, k, 4) for k in range(N)]
    E = mp.log(sum(mp.exp(h[N - 1] + mp.loggamma(k + 1) - h[k]) for k in range(N)))
    print("N=%4d  log E||q||^2 - (N log N - N) = %s;  divided by log N: %s" % (
        N, mp.nstr(E - (N * mp.log(N) - N), 6), mp.nstr((E - (N * mp.log(N) - N)) / mp.log(N), 4)))
