# Curated by Paata Ivanisvili
# Hostile audit A5, evidence only. Attempt to break Theorem K: the quotient  Wolff energy / int S_nu^2 dnu  (without the term Lambda^2 nu(R^d), as in [JNT], Theorem 3.1)
# for measures on which many scales are quiet: generations alternate between "n-dimensional grid" steps, chosen so that nu(B(x,t)) ~ t^s on average.
# nu_K: K generations; in each generation a cube is replaced by a grid of A^{n_k} equal cubes (n_k directions, symmetric), sizes shrink by the factor A.
# The mean dimension is (1/K) sum n_k = s.  At interior points of the grids the odd averages nearly vanish, so S is small except near the edges and at the change of directions.
# If the energy could be large with a small square function, the quotient would grow with the number of scales or with A.  Expected (Theorem K): bounded.
import numpy as np
print('Curated by Paata Ivanisvili')
rng = np.random.default_rng(2)
def f0(x): return np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-9)), 0.0)
def phi(r): return f0(2 - r) / (f0(2 - r) + f0(r - 1))
def digits_measure(pattern, A, npts):
    # points: x = sum_k A^{-k} digit_k, digits in {-(A-1)/2..(A-1)/2} in the active directions of generation k.
    d = max(max(p) for p in pattern) + 1
    X = np.zeros((npts, d)); s = 1.0
    for act in pattern:
        for a in act: X[:, a] += s * (rng.integers(A, size=npts) - (A - 1) / 2)
        s /= A
    return X
def one_point(pattern, A, x_digits, t, s):
    # exact sums by recursion over generations: contribution of the cube tree, pruned when a cube is far (>2t: 0) or tiny (treated as a point mass)
    d = x_digits[0].shape[0]; K = len(pattern)
    scale = [A ** (-k) for k in range(K + 1)]
    x = sum(scale[k] * x_digits[k] for k in range(K))
    cells = [(np.zeros(d), 1.0)]; out_m = 0.0; out_v = np.zeros(d)
    pos = np.zeros((1, d)); mass = np.ones(1)
    for k, act in enumerate(pattern):
        rad = .5 * scale[k] * A / (1 - 1 / A) * d ** .5 / A * A          # radius of the part of the tree below generation k
        r = np.linalg.norm(pos - x, axis=1); keep = r - rad < 2 * t; pos, mass, r = pos[keep], mass[keep], r[keep]
        if rad < t / 60: break
        g = np.arange(A) - (A - 1) / 2; G = np.stack(np.meshgrid(*[g if a in act else np.zeros(1) for a in range(d)], indexing='ij'), -1).reshape(-1, d)
        pos = (pos[:, None, :] + scale[k] * G[None]).reshape(-1, d); mass = np.repeat(mass / len(G), len(G))
    u = x - pos; r = np.linalg.norm(u, axis=1); p = phi(r / t) * mass
    return (mass[r < t]).sum() / t ** s, (p[:, None] * u).sum(0) / t ** (s + 1)
def quotient(pattern, A, n=24):
    d = max(max(p) if len(p) else 0 for p in pattern) + 1; K = len(pattern); s = sum(len(p) for p in pattern) / K
    lt = np.linspace(-(K - 1) * np.log(A), np.log(A) + 3, 14 * K); h = lt[1] - lt[0]; W = S = 0.0
    for _ in range(n):
        dg = []
        for act in pattern:
            v = np.zeros(d)
            for a in act: v[a] = rng.integers(A) - (A - 1) / 2
            dg.append(v)
        for a in lt:
            th, R = one_point(pattern, A, dg, np.exp(a), s); W += h * th ** 2 / n; S += h * (R @ R) / n
    return s, W, S
print('pattern of directions (repeated)      A    s     Wolff     int S^2   quotient   (quotient)*dist(s,Z)')
for name, base in [('(1,0)', [(0,), ()]), ('(2,1)', [(0, 1), (0,)]), ('(1,1,0)', [(0,), (0,), ()]), ('(2,1,0)-mixed', [(0, 1), (1,), (0,), (0, 1)]), ('(1,2) other order', [(1,), (0, 1)])]:
    for A in (3, 5, 9):
        for rep in (2, 3):
            pat = base * rep
            s, W, S = quotient(pat, A, 10)
            print('   %-20s x%d       %2d   %.2f  %8.3f  %8.4f   %8.2f   %8.2f' % (name, rep, A, s, W, S, W / S, W / S * min(s - np.floor(s), np.ceil(s) - s)))
