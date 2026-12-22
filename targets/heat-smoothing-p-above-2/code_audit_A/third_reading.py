"""Checks for the reading of blind_reconstruction_A.md: the factor d - D in Theorem F for trees, Theorem B without the term -delta/2, and the numbers in its proof of Theorem C."""
import itertools
import numpy as np
from mpmath import mp, mpf, acosh, sqrt, log, exp, quad, inf, chebyt, pi, factorial
from signs_lib import cube
rng = np.random.default_rng(23)


def grow(free, depth):
    """random decision tree: list of leaves {coordinate: value}"""
    if depth == 0 or not free or rng.random() < .1: return [{}]
    i = int(rng.choice(free)); rest = [j for j in free if j != i]; return [{i: v, **l} for v in (1, -1) for l in grow(rest, depth - 1)]


# (1) for ANY tail f and any tree of depth D < d:  E HNH + sum_{j <= d-1-D} dist(H, f Q_j)^2 >= (d-D) E H^2, Q_j = functions of degree <= j on every leaf
# (2) Theorem B without -delta/2:  E HNH >= theta_T (d-D) E|f|^p
# (3) dist(H, f Q_j)^2 summed over j <= (1-2/p)^2 (energy inside the leaves) if |f| is replaced by a product on every leaf (Lemma 1 on a leaf)
m1 = m2 = 9.; m3 = 0.; cnt = 0
for trial in range(500):
    n = int(rng.integers(3, 7)); d = int(rng.integers(2, n + 1)); D = int(rng.integers(0, d)); p = float(rng.choice([2.3, 3, 4, 8, 20])); x, deg, W = cube(n)
    c = rng.normal(size=2 ** n) * (deg >= d) * (rng.random(2 ** n) < rng.choice([.3, 1])); f = W @ c
    if trial % 3 == 0: f = np.round(W @ (np.sign(c) * (deg >= d)), 9)
    if np.abs(f).max() < 1e-9: continue
    f[np.abs(f) < 1e-11] = 0; f /= np.mean(np.abs(f) ** p) ** (1 / p); H = np.sign(f) * np.abs(f) ** (p / 2); E = np.mean(H * (W @ (deg * (W.T @ H)))) / 2 ** n
    L = grow(list(range(n)), D); ind = [np.all([x[:, i] == v for i, v in l.items()], axis=0) if l else np.ones(2 ** n, bool) for l in L]; tot = 0; cnt += 1
    for j in range(d - D):
        for l, I in zip(L, ind):
            fr = [i for i in range(n) if i not in l]; cols = [f * I * np.prod(x[:, list(A)], axis=1) for r in range(min(j, len(fr)) + 1) for A in itertools.combinations(fr, r)]
            M = np.array(cols).T[I]; h = H[I]; s = np.linalg.lstsq(M, h, rcond=1e-11)[0]; tot += np.sum((h - M @ s) ** 2) / 2 ** n
    m1 = min(m1, E + tot - (d - D)); th = sum(np.mean(I * np.abs(f) ** (1 + p / 2)) ** 2 / np.mean(I * f * f) for I in ind if np.abs(f[I]).max() > 0); m2 = min(m2, E - th * (d - D))
    R = np.zeros(2 ** n); inner = 0; dd = 0; s = 2 / p
    for l, I in zip(L, ind):
        fr = [i for i in range(n) if i not in l]; u = np.exp(rng.normal(size=(n, 2)) * rng.choice([.2, 1, 2])); R[I] = np.prod([u[i][(x[I][:, i] > 0).astype(int)] for i in fr], axis=0) if fr else 1.
        XI = x[I][:, fr]; RI = R[I]; N = len(RI)
        for j in range(len(fr)):
            M = np.array([RI ** s * np.prod(XI[:, list(A)], axis=1) for r in range(j + 1) for A in itertools.combinations(range(len(fr)), r)]).T; q = np.linalg.qr(M)[0]; dd += np.sum((RI - q @ (q.T @ RI)) ** 2)
        idx = {tuple(t): k for k, t in enumerate(XI)}
        for k, t in enumerate(XI):
            for i in range(len(fr)): y = t.copy(); y[i] *= -1; inner += (RI[k] - RI[idx[tuple(y)]]) ** 2 / 4
    if inner > 1e-9: m3 = max(m3, dd / ((1 - s) ** 2 * inner))
print(f'{cnt} random tails with random trees: min of (1) {m1:.2e}, min of (2) {m2:.2e} (both must be >= 0); max of the quotient in (3) {m3:.6f} (must be <= 1)')
mp.dps = 30; a2 = mpf('1.42'); y0 = sqrt((a2 + sqrt(a2 ** 2 + 4)) / 2); h0 = acosh(y0 / sqrt(a2)) - y0 ** 2 / 2; print('ln2-1/2-ln(1.42)/2 =', mp.nstr(log(2) - .5 - log(a2) / 2, 8), '> 1/64 =', 1 / 64, '; y0 =', mp.nstr(y0, 8), ', h(y0) =', mp.nstr(h0, 8), '; bound for B_60 =', mp.nstr(2 * exp(mpf(1) / 2) * mpf(60) ** .25 * exp(-mpf('0.0501') * 60), 6), '; e^(114/64)/2 =', mp.nstr(exp(mpf(114) / 64) / 2, 6))
for m in (60, 115, 300):
    A = sqrt(a2 * m); t = 2 * quad(lambda u: chebyt(m, u / A) * exp(-u * u / 2) / sqrt(2 * pi), [A, y0 * sqrt(m), y0 * sqrt(m) + 5, y0 * sqrt(m) + 20]); B = (2 * mp.e / m) ** (mpf(m) / 2) * sqrt(factorial(m)) * t; Lm = mpf(2) ** (m - 1) * A ** (-m) * sqrt(factorial(m))
    print(f'm={m}: L_m = {mp.nstr(Lm, 6)} >= {mp.nstr(exp(mpf(m) / 64) / 2, 6)}, B_m = {mp.nstr(B, 6)} <= 1/2, resulting bound for Lambda: {mp.nstr(Lm / (1 + B) - 1, 6)}')
