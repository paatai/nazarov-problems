# Curated by Paata Ivanisvili
"""Numerical test of Lemma 2.5, Lemma 2.6, Proposition 6.1 and Theorem 1.7 (floating point, not used in any proof).

Part 1: the function F = v F_Gamma of the proof of Proposition 6.1 on a grid of 2^16 points, eps = 1/64.  Gamma is a run of integers with
the ranks l+1, ..., l+size.  Printed: max |F|, max sum |f_q||G_q| (bound 2/eps), max r(n)|Fhat(n) - u_n/r(n)| on Gamma (bound 20 eps), and
the sums of |Fhat| over the l frequencies below the run, over the first 3M above it and over the next ones up to 20M (trapezoidal rule).
Part 2: P(n) of Lemma 2.6 for 300 random sets: signs, the largest sum of |P(n)| (bound 2), error of ghat = delta on Lambda.
Part 3: smallest ratio of the two sides of Theorem 1.7 (without c_2, L = 1) in 200 random examples.
"""
import numpy as np

rng = np.random.default_rng(3)
N, eps = 2 ** 16, 1 / 64


def completion(v):
    c = np.fft.fft(v) / N
    h = np.zeros(N, complex)
    h[0] = c[0].real
    h[1:N // 2] = 2 * c[1:N // 2]
    return np.fft.ifft(h) * N


def lattice_function(ns, r, u):
    q = np.floor(np.log2(r)).astype(int)
    tot, F, mass = np.zeros(N, complex), np.zeros(N, complex), np.zeros(N)
    for l in range(q.max(), -1, -1):
        a = np.zeros(N, complex)
        np.add.at(a, (-ns[q == l]) % N, u[q == l] / r[q == l])
        f, G = np.fft.ifft(a) * N, np.exp(-eps * tot)
        F += f * G
        mass += np.abs(f) * np.abs(G)
        tot += completion(np.abs(f))
    return F, mass


def transform(F, ys):
    c, k = np.fft.fft(F) / N, np.fft.fftfreq(N, 1 / N)
    keep = np.abs(c) > 1e-13 * np.abs(c).max()
    c, k = c[keep], k[keep]
    return np.concatenate([np.sinc(ys[i:i + 64, None] + k[None, :]) @ c for i in range(0, len(ys), 64)])


z = np.exp(2j * np.pi * np.arange(N) / N)
for l, size, shift, sparse, kind in [(0, 200, .5, False, 'random'), (300, 300, .5, False, 'random'), (300, 300, .5, False, 'alternating'),
                                     (50, 600, .3, True, 'random'), (1000, 100, .01, False, 'alternating'), (700, 900, .5, False, 'chirp')]:
    gaps = np.where(rng.random(size) < .8, 1, rng.integers(1, 5, size)) if sparse else np.ones(size, int)
    ns = np.cumsum(gaps) - gaps[0]
    r = l + 1 + np.arange(size)
    M = r[-1]
    u = {'random': np.exp(2j * np.pi * rng.random(size)), 'alternating': (-1.0 + 0j) ** np.arange(size),
         'chirp': np.exp(1j * np.pi * np.arange(size) ** 2 / size)}[kind]
    F0, mass = lattice_function(ns, r, u)
    F = F0 * (1 + z) / (1 + z + eps ** 2 / M)
    e = (np.abs(transform(F, ns.astype(float)) - u / r) * r).max()
    below = np.abs(transform(F, -1 - shift - np.arange(l))).sum() if l else 0.0
    i = np.unique(np.concatenate([np.arange(1, 3 * M + 1), np.round(np.geomspace(3 * M, 20 * M, 300)).astype(int)]))
    v = np.abs(transform(F, ns[-1] + i + shift))
    print(f"l={l} size={size} shift={shift} {kind}: max|F|={np.abs(F).max():.3f}, mass={mass.max():.3f} (bound {2 / eps:.0f}); on the run {e:.4f} "
          f"(bound {20 * eps:.3f}); below {below:.3f}; above {v[:3 * M].sum():.3f} + {np.trapezoid(v[3 * M - 1:], i[3 * M - 1:]):.3f}", flush=True)

big = err = 0
for trial in range(300):
    M = int(rng.integers(2, 30))
    L = [0.0]
    for s in (1, -1):
        x = 0.0
        while True:
            x += 1 + rng.choice([0, 1e-3, rng.random(), 2 * rng.random()])
            if x >= M + 1:
                break
            L.append(s * x)
    L = np.array(L)
    ks = np.array([k for k in range(-M, M + 1) if k])
    nu = np.array([([x for x in L if (k <= x < k + 1 if k > 0 else k - 1 < x <= k)] or [k])[0] for k in ks], float)
    P = np.array([(-1.0) ** int(n + 1) * (1 - n / nu[ks == n][0]) * np.prod((1 - n / nu[ks != n]) / (1 - n / ks[ks != n])) for n in ks])
    sg = (-1.0) ** (ks % 2)
    assert (sg * P <= 1e-12).all() and abs(1 + (sg * P).sum() - np.prod(ks / nu)) < 1e-9
    big = max(big, 1 + np.abs(P).sum())
    err = max(err, np.abs(np.sinc(L) + np.sinc(L[:, None] - ks[None, :]) @ P - (L == 0)).max())
print(f"Lemma 2.6: largest sum |P(n)| = {big:.4f} (bound 2), error of ghat = delta on Lambda {err:.0e}")

t = (np.arange(40000) + .5) / 40000 - .5
worst = np.inf
for trial in range(200):
    n = int(rng.integers(2, 80))
    lam = np.sort(rng.random(n) * rng.choice([1, 5, 30, 200]))
    a = rng.random(n) ** rng.integers(1, 6) + 1j * rng.normal(size=n) * rng.choice([0, 1, 10])
    worst = min(worst, np.abs(np.exp(2j * np.pi * np.outer(t, lam)) @ a).mean() / (a.real / np.arange(1, n + 1)).sum())
print(f"Theorem 1.7: smallest ratio in 200 random examples {worst:.3f}")
