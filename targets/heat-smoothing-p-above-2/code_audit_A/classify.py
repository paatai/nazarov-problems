"""How many of the solutions found by signs.py are tensor products of two mean-zero blocks?  (|f| = prod(1+a_i x_i), f of level d = 2, n = 3, 4)"""
import itertools
import numpy as np
from signs_lib import cube, ratio, cF, solve
rng = np.random.default_rng(11)


def is_tensor(f, n):
    F = f.reshape((2,) * n)
    for r in range(1, n // 2 + 1):
        for A in itertools.combinations(range(n), r):
            B = [i for i in range(n) if i not in A]; M = F.transpose(list(A) + B).reshape(2 ** r, -1); s = np.linalg.svd(M, compute_uv=False)
            if s[1] < 1e-7 * s[0] and abs(M.sum(0)).max() < 1e-7 * s[0] and abs(M.sum(1)).max() < 1e-7 * s[0]: return True
    return False


for n in (3, 4):
    x, deg, W = cube(n); low = W[:, deg <= 1]; seen = {}; pats = []
    if n == 3: pats = [np.array((1,) + s, float) for s in itertools.product((1, -1), repeat=7)]
    else:
        for _ in range(4000):
            q = rng.normal(size=16) * (rng.random(16) < rng.choice([.2, .4, 1])) * (deg >= rng.integers(0, 3)); pats.append(np.sign(W @ q + 1e-9))
    for sig in pats:
        for st in range(12 if n == 3 else 4):
            a = solve(sig, x, low, rng)
            if a is not None and (np.abs(a) > 1e-6).any(): seen[(tuple(sig.astype(int)), tuple(np.round(a, 5)))] = sig * np.prod(1 + a * x, axis=1)
    nt = [f for f in seen.values() if not is_tensor(f, n)]; full = [f for (s, a), f in seen.items() if min(map(abs, a)) > 1e-4]
    w = {p: min((ratio(f, p, deg, W) for f in nt), default=np.nan) for p in (2.5, 4, 6, 12)}
    print(f'n={n}, d=2: {len(seen)} solutions with non-constant modulus, {len(nt)} not tensor products, {len(full)} with all a_i != 0; min of E|f|^(p-2) f Nf / E|f|^p over the non-tensor ones: ' + ', '.join(f'p={p}: {v:.3f} (Theorem F: {2*cF(p):.3f})' for p, v in w.items()))
