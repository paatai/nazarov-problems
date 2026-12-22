# Curated by Paata Ivanisvili
# Sanity checks (floating point, evidence only) for constructor_A.md:
#  (1) Theorem B: <H,NH> >= ((1-delta) theta_T - delta/2) d for d-tails f and decision trees T of depth <= delta d, H = sgn(f)|f|^{p/2}
#  (2) the two-point inequality behind E |f|^{p-2} f N f >= (4(p-1)/p^2) <H,NH>
#  (3) Theorem C: K(t,G;L^1,L^2)/|G|_1 for G = product of normalized sums of three signs
import itertools
import numpy as np
from math import comb, log, sqrt, exp

rng = np.random.default_rng(5)

def cube(n):
    return np.array(list(itertools.product([1, -1], repeat=n)))

def wht(f):
    f = f.astype(float).copy(); h = 1; N = len(f)
    while h < N:
        f = f.reshape(-1, 2 * h); a = f[:, :h].copy(); b = f[:, h:].copy()
        f[:, :h] = a + b; f[:, h:] = a - b; f = f.reshape(-1); h *= 2
    return f / N

def level(n):
    return np.array([bin(i).count("1") for i in range(2 ** n)])

def apply_N(f, lev):
    return wht(wht(f) * lev) * len(f)

def tail(f, lev, d):
    c = wht(f); c[lev < d] = 0
    return wht(c) * len(f)

def tree_leaves(n, depth, X, f, p):
    """greedy decision tree: query the coordinate that makes the leaves flattest"""
    leaves = [(np.ones(len(X), bool), [])]
    def score(mask):
        a = np.sum(np.abs(f[mask]) ** (1 + p / 2)); b = np.sum(f[mask] ** 2)
        return a * a / b if b > 0 else 0.0
    for _ in range(depth):
        new = []
        for mask, used in leaves:
            best = None
            for i in range(n):
                if i in used: continue
                m1 = mask & (X[:, i] == 1); m2 = mask & (X[:, i] == -1)
                s = score(m1) + score(m2)
                if best is None or s > best[0]: best = (s, i, m1, m2)
            new += [(best[2], used + [best[1]]), (best[3], used + [best[1]])]
        leaves = new
    return sum(score(m) for m, _ in leaves) / len(X)

print("Curated by Paata Ivanisvili")
print("(1),(2): minimum over random tails of  <H,NH> - ((1-delta) theta_T - delta/2) d  and of  E|f|^{p-2}f N f - 4(p-1)/p^2 <H,NH>  (|f|_p = 1); both must be >= 0")
for p in (2.5, 4.0, 7.0):
    m1 = m2 = np.inf
    for trial in range(150):
        n = int(rng.integers(5, 11)); d = int(rng.integers(1, n + 1)); X = cube(n); lev = level(n)
        # index i of the transform corresponds to the bits of i; the cube is ordered in the same way
        base = rng.standard_normal(2 ** n) * np.exp(rng.uniform(0, 3) * rng.standard_normal(2 ** n))
        if trial % 3 == 0: base = np.prod(1 + rng.uniform(-1, 1, n) * X, axis=1)
        f = tail(base, lev, d); nf = np.mean(np.abs(f) ** p) ** (1 / p)
        if nf < 1e-12: continue
        f = f / nf; H = np.sign(f) * np.abs(f) ** (p / 2)
        E = np.mean(H * apply_N(H, lev)); Ep = np.mean(np.sign(f) * np.abs(f) ** (p - 1) * apply_N(f, lev))
        m2 = min(m2, Ep - 4 * (p - 1) / p ** 2 * E)
        for depth in range(0, min(d, 4)):
            dl = depth / d; th = tree_leaves(n, depth, X, f, p)
            m1 = min(m1, E - ((1 - dl) * th - dl / 2) * d)
    print(f"  p={p}: {m1:.4f}   {m2:.4f}")
print("(3): D, upper bound for K(t,G;L1,L2)/|G|_1 by truncation at the best level, at t=|G|_1/|G|_2;  2 exp(-D/64)")
for D in (32, 64, 128, 256, 512, 1024):
    # |G| = 3^{(2M-D)/2}, M ~ Bin(D,1/4)
    lw = np.array([log(comb(D, m)) + m * log(1 / 4) + (D - m) * log(3 / 4) for m in range(D + 1)])
    lg = np.array([(2 * m - D) / 2 * log(3) for m in range(D + 1)])
    l1 = D * log(sqrt(3) / 2)
    q1 = np.exp(lw + lg - l1); q2 = np.exp(lw + 2 * lg)
    best = min(q1[m:].sum() + sqrt(q2[:m].sum()) for m in range(D + 2))
    print(f"  {D:5d}  {best:.3e}   {2 * exp(-D / 64):.3e}")
