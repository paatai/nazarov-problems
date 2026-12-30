# Curated by Paata Ivanisvili
# Paper audit 1: Lemma 6.2, Theorem 1.3(a), Remark 7.1 and Proposition 1.4 against sets E made of a few intervals. Own code.
import numpy as np
rng = np.random.default_rng(8)
n = 6000
sig = (np.arange(n) + 0.5) / n * np.pi
V = np.sin(sig / 2) ** 2


class Set:
    """union of the intervals [a_i,b_i], increasing; inverse of the counting function"""
    def __init__(self, ab):
        self.a, self.b = ab[:, 0], ab[:, 1]
        self.len = self.b - self.a; self.cum = np.concatenate([[0], np.cumsum(self.len)]); self.m = self.cum[-1]

    def inv(self, u):
        i = np.clip(np.searchsorted(self.cum, u, side='right') - 1, 0, len(self.a) - 1)
        return self.a[i] + (u - self.cum[i])

    def cut(self, lo, hi):
        a, b = np.maximum(self.a, lo), np.minimum(self.b, hi); k = b > a + 1e-13
        return Set(np.stack([a[k], b[k]], 1)) if k.any() else None


def randset(k):
    e = np.sort(rng.random(2 * k)); return e.reshape(-1, 2)


def lg(par, t):
    h, z, lr = par; r = np.exp(lr)
    return 0.5 * np.log(np.maximum((1 - r) ** 2 + 4 * r * np.sin(0.5 * h * (t[:, None] - z)) ** 2, 1e-300)).sum(1)


grid = np.linspace(0, 1, 20001)


def defect(par, ab, which):
    N = len(par[0]); s = Set(ab)
    if s.m < 1e-4:
        return 9.0
    if which == 'lemma':
        t0, M = 1.0, lg(par, np.array([1.0]))[0]
    else:
        y = lg(par, grid); i = int(np.argmax(y)); t0, M = grid[i], y[i]
    if M < -12:
        return 9.0
    if which == 'mean':
        u = (np.arange(n) + 0.5) / n * s.m
        return (np.mean(lg(par, s.inv(u))) - M) + N * np.log(2 * np.e / s.m)
    val = 0.0
    for p in (s.cut(0, t0), s.cut(t0, 1)):
        if p is not None and p.m > 1e-12:
            val += p.m / s.m * np.mean(lg(par, p.inv(p.m * V)))
    return val - M + N * np.log(4 / s.m)


def search(which, N, runs=30, steps=500):
    best = 9.0
    for _ in range(runs):
        par = [2 * np.pi * np.exp(rng.uniform(-1.5, 2.5, N)), rng.uniform(-0.2, 1.2, N), rng.normal(size=N) * rng.choice([0, 0, 0.1])]
        ab = randset(int(rng.integers(1, 6))); cur = defect(par, ab, which); sc = 0.2
        for _ in range(steps):
            p2 = [np.clip(par[0] * np.exp(sc * rng.normal(size=N)), 0.05, 200), par[1] + sc * rng.normal(size=N), par[2] * (1 + sc * rng.normal(size=N))]
            a2 = np.sort(np.clip(ab.ravel() + sc * rng.normal(size=ab.size) * (rng.random(ab.size) < 0.6), 0, 1)).reshape(-1, 2)
            if rng.random() < 0.5:
                p2 = par
            v = defect(p2, a2, which)
            if v < cur:
                cur, par, ab = v, p2, a2
            else:
                sc = max(0.985 * sc, 1e-3)
        best = min(best, cur)
    return best


print('smallest value of (left - right) of the printed inequalities, must be >= 0')
print('Lemma 6.2 (one factor)            %.5f' % search('lemma', 1, 60))
for N in (1, 2, 3):
    print('Theorem 1.3(a), N=%d              %.5f' % (N, search('log', N)), flush=True)
for N in (1, 2, 3):
    print('Proposition 1.4, N=%d             %.5f' % (N, search('mean', N)), flush=True)
