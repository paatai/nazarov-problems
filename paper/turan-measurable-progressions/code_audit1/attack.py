# Curated by Paata Ivanisvili
# Paper audit 1: attempts to refute Theorems 1.1, 1.2, 1.3(a), Proposition 1.4 and Lemma 6.2. Own code.
# For a sum p with maximum M on I the worst set for the level s is E(s) = {t in I : |p| <= s M}.
#   Theorem 1.1 / 1.2(b):  F1 = |E(s)| / (4 |I| (s/2)^(1/N)) < 1 ;   Theorem 1.2(a):  F2 = |E(s)| / (4 |I| s^(1/N)) <= 1.
import numpy as np
rng = np.random.default_rng(5)
G = 4001
x = (np.arange(G) + 0.5) / G
S = np.exp(-np.linspace(0.0, 9, 70))


def ratio(logp, N, half):
    m = logp.max(); y = np.sort(logp - m)
    frac = np.searchsorted(y, np.log(S), side='right') / G
    frac = np.minimum(frac, 1.0)
    k = frac > 40 / G                     # ignore sets that the grid does not resolve
    return np.max(frac[k] / (4 * (S[k] * (0.5 if half else 1)) ** (1 / N))) if k.any() else 0.0


def logprod(L, h, z0, lr):
    r = np.exp(lr)
    a = (1 - r)[:, None] ** 2 + 4 * r[:, None] * np.sin(0.5 * h[:, None] * (L * x[None] - z0[:, None])) ** 2
    return 0.5 * np.log(np.maximum(a, 1e-300)).sum(0)


def climb(N, mode, steps=350):
    # mode 'prog': equal steps, any length;  'short': |h| <= 2 pi/|I|;  'any': arbitrary steps
    L = 1.0
    if mode == 'prog':
        h = np.full(N, 2 * np.pi * np.exp(rng.uniform(-3, 1.5)))
    elif mode == 'short':
        h = 2 * np.pi * rng.random(N)
    else:
        h = 2 * np.pi * np.exp(rng.uniform(-2, 2, N))
    z0 = rng.uniform(-0.2, 1.2, N); lr = rng.normal(size=N) * rng.choice([0, 0.02, 0.5])
    half = mode != 'any'
    cur = ratio(logprod(L, h, z0, lr), N, half); sc = 0.2
    for _ in range(steps):
        h2 = h.copy(); z2 = z0 + sc * rng.normal(size=N) * (rng.random(N) < 0.7); l2 = lr + sc * rng.normal(size=N) * (rng.random(N) < 0.4)
        if rng.random() < 0.3:
            l2 = l2 * 0
        if mode == 'prog':
            h2 = np.full(N, h[0] * np.exp(sc * rng.normal()))
        elif mode == 'short':
            h2 = np.clip(h + sc * 6 * rng.normal(size=N), 0.02, 2 * np.pi)
        else:
            h2 = np.clip(h * np.exp(sc * rng.normal(size=N)), 0.02, 200)
        v = ratio(logprod(L, h2, z2, l2), N, half)
        if v > cur:
            cur, h, z0, lr = v, h2, z2, l2
        else:
            sc = max(sc * 0.985, 2e-3)
    return cur, h, z0, lr


def fine(par, N, half, n=2000001):
    """the same quotient on a grid of 2 million points, only sets with at least 2000 points (error below 0.2 per cent)"""
    _, h, z0, lr = par
    y = (np.arange(n) + 0.5) / n
    r = np.exp(lr); lp = np.zeros(n)
    for k in range(N):
        lp += 0.5 * np.log(np.maximum((1 - r[k]) ** 2 + 4 * r[k] * np.sin(0.5 * h[k] * (y - z0[k])) ** 2, 1e-300))
    srt = np.sort(lp - lp.max())
    ss = np.exp(-np.linspace(0, 14, 1500)); frac = np.searchsorted(srt, np.log(ss), side='right') / n
    k = frac > 2000 / n
    q = frac[k] / (4 * (ss[k] * (0.5 if half else 1)) ** (1 / N))
    i = int(np.argmax(q))
    return q[i], ss[k][i], frac[k][i]


if __name__ == '__main__':
    for mode, name in [('prog', 'Theorem 1.1, factor 1/2'), ('short', 'Theorem 1.2(b), factor 1/2'), ('any', 'Theorem 1.2(a), no factor 1/2')]:
        for N in [1, 2, 3, 4, 6]:
            half = mode != 'any'
            runs = sorted((climb(N, mode) for _ in range(24)), key=lambda t: -t[0])[:4]
            best = max((fine(t, N, half) + (t,) for t in runs), key=lambda t: t[0])
            extra = '' if half else '  (with the factor 1/2 it would be %.4f)' % (best[0] * 2 ** (1 / N))
            print('%-32s N=%d: coarse %.4f, fine grid %.4f at s=%.2e, |E|/|I|=%.3f%s' % (name, N, runs[0][0], best[0], best[1], best[2], extra), flush=True)
