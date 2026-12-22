"""Theorem F, no condition on the signs: search for tails f with |f| = prod (1+a_i x_i) and arbitrary signs.  Which of the solutions are
tensor products of mean-zero blocks is tested in classify.py (n = 3: all of them); signs_tree.py has functions that are not.

For n = 3, d = 2 all 128 sign patterns (up to a global sign) are tried; the 4 equations E f = 0, E f x_j = 0 are solved for a in [-1,1]^3 by
Gauss-Newton from random starts.  For n = 4, d = 2 random and structured sign patterns.  Then the inequality of Theorem F is evaluated.
Also: minimum of E|f|^(p-2) f Nf / E|f|^p for d = 1 over product moduli (all sign patterns, n = 2, 3)."""
import itertools
import numpy as np
rng = np.random.default_rng(5)


def cube(n):
    x = np.array(list(itertools.product((1, -1), repeat=n)), float); S = np.array(list(itertools.product((0, 1), repeat=n)))
    W = np.array([[np.prod(np.where(s == 1, y, 1.0)) for s in S] for y in x]); return x, S.sum(1), W


def ratio(f, p, deg, W):
    N = W @ (deg * (W.T @ f / len(f))); return float(np.mean(np.sign(f) * np.abs(f) ** (p - 1) * N) / np.mean(np.abs(f) ** p) )


cF = lambda p: 2 * (p - 1) / (p * p - 2 * p + 2)
for n, pats in ((3, 'all'), (4, 'sample')):
    x, deg, W = cube(n); low = W[:, deg <= 1]; found = 0; nontriv = 0; worst = {p: 9.0 for p in (2.5, 4, 6, 12)}; kinds = set()
    P = [np.array((1,) + s, float) for s in itertools.product((1, -1), repeat=2 ** n - 1)] if pats == 'all' else []
    if pats == 'sample':
        for _ in range(1500):
            q = rng.integers(0, 2, 16) * (deg <= 2 if rng.random() < .5 else 1) * (rng.random(16) < rng.choice([.2, .5, 1])); P.append(np.sign(W @ (q * rng.normal(size=16)) + 1e-9))
    for sig in P:
        for st in range(12 if n == 3 else 4):
            a = rng.uniform(-1, 1, n) * rng.choice([.1, .9])
            for it in range(40):
                m = np.prod(1 + a * x, axis=1); F = low.T @ (sig * m) / len(m)
                J = np.array([low.T @ (sig * np.prod(1 + np.delete(a, i) * np.delete(x, i, 1), axis=1) * x[:, i]) / len(m) for i in range(n)]).T
                a = np.clip(a - np.linalg.lstsq(J, F, rcond=None)[0], -1, 1)
                if np.abs(F).max() < 1e-14: break
            f = sig * np.prod(1 + a * x, axis=1)
            if np.abs(low.T @ f).max() / len(f) < 1e-11 and np.abs(f).max() > 1e-6:
                found += 1; big = int((np.abs(a) > 1e-6).sum())
                if big: nontriv += 1; kinds.add((tuple(sig.astype(int)), tuple(np.round(a, 4))))
                for p in worst: worst[p] = min(worst[p], ratio(f, p, deg, W) / (2 * cF(p)))
    print(f'n={n}, d=2: solutions {found}, with a non-constant modulus {nontriv} (different: {len(kinds)}); min ratio to the bound of Theorem F: ' + ', '.join(f'p={p}: {v:.3f}' for p, v in worst.items()))
    if n == 3: print('   examples (a):', sorted({k[1] for k in kinds})[:6])

print('d = 1, product moduli: min over sign patterns and a of  E|f|^(p-2) f Nf / E|f|^p  (the bound of Theorem F in brackets)')
from scipy.optimize import minimize
for n in (2, 3):
    x, deg, W = cube(n)
    for p in (3.0, 6.0, 12.0):
        best = (9.0, None)
        for s in itertools.product((1, -1), repeat=2 ** n - 1):
            sig = np.array((1,) + s, float)
            def val(b):
                a = np.tanh(b); A = np.prod(1 + a * x[:, :-1], axis=1); u = (sig * A).mean(); v = (sig * A * x[:, -1]).mean()
                if abs(v) < 1e-13 or abs(u / v) > 1: return 9 + abs(u)
                return ratio(sig * A * (1 - u / v * x[:, -1]), p, deg, W)
            for st in range(3 if n == 3 else 8):
                r = minimize(val, rng.normal(size=n - 1) * 1.5, method='Nelder-Mead', options={'maxiter': 200}); best = min(best, (r.fun, s), key=lambda t: t[0])
        print(f'   n={n}, p={p}: {best[0]:.4f} ({cF(p):.4f})')
