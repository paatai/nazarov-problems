# Curated by Paata Ivanisvili
"""Numerical checks for the two-sided case (constructor_A_twosided.md). Not used in the proof.

For a random step weight on a dyadic tree and a random set T of leaves the script computes on a lattice of the square 0<=p,q<=1
the minimal cost G_J of reaching |psi|>=1 on T (waiting steps allowed) for +-1 moves, by exact separately convex envelopes.

Check 1 (property (N) of the proof): V=-G_J is nowhere strictly concave in the open square: for every lattice point the maximum over many
        directions e of the second difference D_ee V is >= 0 up to rounding.
Check 2 (the theorem): the largest gain of |eps|<=1 splits and |eps|<=1 waiting moves over the +-1 function; it is a lattice effect that
        must tend to 0 like 1/N (rescaled copies are not lattice points).
Usage: python3 twosided_checks.py
"""
import numpy as np, random


def env1(y):
    hull = []
    for i in range(len(y)):
        while len(hull) >= 2 and (y[hull[-1]] - y[hull[-2]]) * (i - hull[-2]) >= (y[i] - y[hull[-2]]) * (hull[-1] - hull[-2]): hull.pop()
        hull.append(i)
    return np.interp(np.arange(len(y)), hull, y[hull])


def sepconv(v):
    while True:
        o = v.copy(); v = np.apply_along_axis(env1, 0, v); v = np.apply_along_axis(env1, 1, v)
        if np.abs(o - v).max() < 1e-13: return v


def grids(N):
    g = np.arange(N + 1) / N; return np.meshgrid(g, g, indexing='ij')


def splits(A, B, N, eps):
    """best split value at every interior lattice point; eps: also all pairs with dp*dq<=0"""
    r = np.full((N + 1, N + 1), np.inf)
    for a in range(-N, N + 1):
        for b in (range(-N, N + 1) if eps else (range(-N, N + 1) if a == 0 else (0,))):
            if a * b > 0: continue
            i0, i1, j0, j1 = abs(a), N - abs(a), abs(b), N - abs(b)
            if i0 > i1 or j0 > j1: continue
            I, J = slice(i0, i1 + 1), slice(j0, j1 + 1)
            r[I, J] = np.minimum(r[I, J], .5 * (A[i0 + a:i1 + a + 1, j0 + b:j1 + b + 1] + B[i0 - a:i1 - a + 1, j0 - b:j1 - b + 1]))
    return r


def close(r, m, P, Q, N, eps):
    b = np.zeros_like(r, bool); b[0] = b[-1] = True; b[:, 0] = b[:, -1] = True
    r = np.where(b, m * np.abs(P - Q), r)
    while True:
        r = sepconv(r)
        if not eps: return r
        s = np.where(b, r, np.minimum(r, splits(r, r, N, True)))
        if np.abs(s - r).max() < 1e-12: return s
        r = s


def tree(depth, w, rnd, D, PT):
    if depth == 0 or rnd.random() < .15: return ('leaf', w, rnd.random() < PT)
    d = w * D * rnd.uniform(-1, 1); return ('node', tree(depth - 1, w + d, rnd, D, PT), tree(depth - 1, w - d, rnd, D, PT))


def G(t, N, eps, P, Q):
    if t[0] == 'leaf': return t[1] * (P + Q - 2 * P * Q if t[2] else np.abs(P - Q)), t[1]
    A, mA = G(t[1], N, eps, P, Q); B, mB = G(t[2], N, eps, P, Q); m = min(mA, mB)
    return close(splits(A, B, N, eps), m, P, Q, N, eps), m


def propertyN(G0, N, S):
    V = -G0; best = np.full((N + 1, N + 1), -np.inf)
    for a in range(-S, S + 1):
        for b in range(0, S + 1):
            if (a, b) == (0, 0) or (b == 0 and a < 0): continue
            A = abs(a); c, d = slice(A, N + 1 - A), slice(b, N + 1 - b)
            D = (V[A + a:N + 1 - A + a, 2 * b:N + 1] + V[A - a:N + 1 - A - a, 0:N + 1 - 2 * b] - 2 * V[c, d]) * N * N / (a * a + b * b)
            best[c, d] = np.maximum(best[c, d], D)
    return best[2:N - 1, 2:N - 1].min()


if __name__ == '__main__':
    print('Check 1: min over lattice points of max over directions |a|,|b|<=S of D_ee V  (theory: >= 0)')
    for depth, D, PT, n in ((1, .9, .6, 6), (2, .9, .6, 8), (3, .95, .5, 8)):
        for N in (48,):
            P, Q = grids(N); res = []
            for s in range(n):
                g, m = G(tree(depth, 1.0, random.Random(100 * depth + s), D, PT), N, False, P, Q); res.append([propertyN(g, N, S) for S in (3, 8, 20)])
            print('  depth %d N %d, %d trees:  S=3: %.3f   S=8: %.3f   S=20: %.2e' % ((depth, N, n) + tuple(np.min(res, axis=0))), flush=True)
    print('Check 2: max over the lattice of (G for +-1 moves) - (G for |eps|<=1 moves); N times the maximum in brackets')
    for depth, D, PT, n in ((1, .9, .6, 6), (2, .9, .6, 6), (3, .95, .5, 5)):
        for N in (12, 24, 48) if depth < 3 else (12, 24):
            P, Q = grids(N); res = []
            for s in range(n):
                t = tree(depth, 1.0, random.Random(100 * depth + s), D, PT); a, _ = G(t, N, False, P, Q); b, _ = G(t, N, True, P, Q); res.append((a - b).max())
            print('  depth %d N %d, %d trees: %.2e  (%.3f)' % (depth, N, n, max(res), N * max(res)), flush=True)
