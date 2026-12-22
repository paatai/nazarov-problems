"""Curated by Paata Ivanisvili

Steps 3-5 of Lemma 3 (constructor_A2.md): the sum over good cubes
   S = sum_{k>=0} sum_{P in D_k, int_{3P}F < L l(P)}  l(P)^{1-d}  int_{3P}F^{1/p}  int_{3P}F^{1/q}   <=  C(d,p,q) L int F .
We evaluate S/(L int F) for F = level-K multiplicative cascades and self-similar measures with int F = 1 and growing depth K.
If the claim is right the ratio stays bounded as K grows (for sigma <= d/(d-1)); for sigma > d/(d-1), d = 3, it must be able to grow.
"""
import numpy as np

def ring3(a):
    """sum over the 3^d neighbours (periodic; harmless here)"""
    for ax in range(a.ndim):
        a = a + np.roll(a, 1, ax) + np.roll(a, -1, ax)
    return a

def coarsen(a):
    for ax in range(a.ndim):
        s = list(a.shape); s[ax] //= 2; s.insert(ax + 1, 2)
        a = a.reshape(s).sum(ax + 1)
    return a

def ratio(F, p, q, L):
    d, n = F.ndim, F.shape[0]
    h = 1.0 / n
    a, b, c = F * h ** d, F ** (1 / p) * h ** d, F ** (1 / q) * h ** d
    tot = a.sum(); S = 0.0; ell = h
    while True:
        A, B, C = ring3(a), ring3(b), ring3(c)
        good = A < L * ell
        S += np.sum((B * C)[good]) * ell ** (1 - d)
        if a.shape[0] <= 4: break
        a, b, c = coarsen(a), coarsen(b), coarsen(c); ell *= 2
    return S / (L * tot)

def cascade(d, K, weights, rng, shuffle=True):
    F = np.ones((1,) * d)
    for _ in range(K):
        n = F.shape[0]
        W = np.empty((n,) * d + (2 ** d,))
        if shuffle:
            order = np.argsort(rng.random((n,) * d + (2 ** d,)), axis=-1)
            W[...] = np.asarray(weights)[order]
        else:
            W[...] = weights
        G = np.empty((2 * n,) * d)
        for j in range(2 ** d):
            sl = tuple(slice((j >> i) & 1, None, 2) for i in range(d))
            G[sl] = F * W[..., j]
        F = G
    return F * F.size / F.sum()

if __name__ == "__main__":
    rng = np.random.default_rng(3)
    L = 5.0
    fam2 = {"dim 1 (2 of 4 children)": [2, 2, 0, 0], "dim ~1 multifractal": [2.6, 1.2, .2, 0], "dim 1.58 (3 of 4)": [4 / 3, 4 / 3, 4 / 3, 0],
            "point-like": [3.6, .3, .1, 0], "mixed": [2.2, 1.4, .3, .1]}
    print("d=2")
    for (p, q) in [(1.5, 1.5), (1.1, 1.1), (1.02, 1.02), (1.05, 3.0)]:
        for name, w in fam2.items():
            print(f"  sigma={1/p+1/q:.3f} {name:26s}", "  ".join(f"K={K}: {ratio(cascade(2, K, w, rng), p, q, L):6.3f}" for K in (4, 6, 8, 10)))
    fam3 = {"dim 1 (2 of 8 children)": [4, 4] + [0] * 6, "dim 1 multifractal": [5, 2, 1, 0, 0, 0, 0, 0], "dim 2 (4 of 8)": [2] * 4 + [0] * 4,
            "dim 1.3": [3.2, 3.2, 1.0, .6, 0, 0, 0, 0]}
    print("d=3 (endpoint sigma = d/(d-1) = 1.5, and sigma = 1.8 beyond it)")
    for (p, q) in [(4 / 3, 4 / 3), (1.2, 1.5), (1.111, 1.111)]:
        for name, w in fam3.items():
            print(f"  sigma={1/p+1/q:.3f} {name:26s}", "  ".join(f"K={K}: {ratio(cascade(3, K, w, rng), p, q, L):7.3f}" for K in (3, 5, 7)))
