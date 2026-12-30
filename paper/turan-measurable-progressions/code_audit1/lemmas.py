# Curated by Paata Ivanisvili
# Paper audit 1: random tests of Lemma 3.1, Lemma 3.2, Lemma 6.1, Lemma 6.2, (8.2) as printed. Own code.
import numpy as np
rng = np.random.default_rng(11)
TWO = 2 * np.pi


def dist(t, z0, d):
    u = np.mod(t - z0, d)
    return np.minimum(u, d - u)


bad = 0; worst = np.inf; strict_min = np.inf; worst2 = np.inf
for trial in range(60000):
    d = 1.0; L = d if trial % 5 == 0 else d * max(1e-3, rng.random() ** rng.integers(1, 3))
    al = rng.random() * d; z0 = 0.0
    r = np.exp(rng.normal() * rng.choice([0, 0.05, 1])); mode = trial % 4
    t0 = al + L * (rng.random() if mode else rng.choice([0, 1, 0.5]))
    if mode == 2:
        t0 = min(max(np.round(al + L / 2) + rng.choice([-1, 1]) * 1e-3 * rng.random(), al), al + L)
    f = lambda t: np.sqrt((1 - r) ** 2 + 4 * r * np.sin(np.pi * (t - z0) / d) ** 2)
    if f(t0) < 1e-12:
        continue
    t = al + L * np.concatenate([np.linspace(0, 1, 301), rng.random(50)])
    t = t[np.abs(t - t0) > 1e-9 * L]
    c = np.where(t > t0, t - t0, t - t0 + L)
    q = f(t) / f(t0)
    # chi as in the proof
    r0 = dist(t0, z0, d)
    Z = np.arange(np.ceil(al - 1e-15), np.floor(al + L + 1e-15) + 1)
    Z = Z[(Z >= al - 1e-12) & (Z <= al + L + 1e-12)]
    if r0 < 1e-14:
        chis = [0.3 * L]
    elif len(Z):
        chis = [(x - t0 + L) if x < t0 else (x - t0) for x in Z]
    else:
        chis = [al + L - t0]
    ok = False
    for chi in chis[:1]:
        m = np.min(q - np.abs(c - chi) / L)
        ok = m > -1e-9
        worst = min(worst, m)
        s = (np.abs(c - chi) > 1e-3 * L) & (np.abs(c - chi) < (1 - 1e-3) * L)
        if s.any():
            strict_min = min(strict_min, np.min((q - np.abs(c - chi) / L)[s]))
        if L == d:
            worst2 = min(worst2, np.min(q - np.minimum(1, 2 * np.abs(c - chi) / L)))
    bad += (not ok)
print('Lemma 3.2: violations %d, smallest difference %.2e, in the strict range %.2e, (3.5) for L = d: %.2e' % (bad, worst, strict_min, worst2))

# Lemma 6.1 (a), (b)
sig = (np.arange(400000) + 0.5) / 400000 * np.pi; v = np.sin(sig / 2) ** 2; sq = np.sin(sig) / 2
ea = 0
for _ in range(300):
    tau = rng.choice([0, 1, rng.random()]); R = np.exp(2 * rng.normal())
    ea = max(ea, abs(np.mean(np.abs(v - tau) < R * sq) - 2 / np.pi * np.arctan(R)))
print('Lemma 6.1(a): largest error %.1e (grid 2.5e-6)' % ea)
q = 0
for k in range(3000):
    m = int(rng.integers(1, 8)); kind = k % 4
    vj = {0: rng.random(m), 1: np.sin(np.pi * (np.arange(m) + 0.5) / (2 * m)) ** 2, 2: np.arange(m) / max(m - 1, 1), 3: np.zeros(m)}[kind]
    K = np.exp(rng.normal() * 2 - 1) * (np.ones(m) if k % 3 else rng.random(m))
    if kind == 1 and k % 3:
        K = K[0] * np.sqrt(vj * (1 - vj)) + 1e-9
    s2 = sig[::20]; vv = v[::20]
    M = np.max(K[:, None] / np.abs(vv[None] - vj[:, None]), axis=0)
    val = np.mean(np.log(np.maximum(M, 1)))
    q = max(q, val / np.sqrt(32 * K.sum() / (np.pi * np.e)))
print('Lemma 6.1(b): largest quotient left/right = %.4f' % q)
