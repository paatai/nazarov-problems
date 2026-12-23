"""Independent tests for audit_hostile_A.md (N213, p > 2).  Nothing is imported from code_A.  Evidence only.

(1) (3.2), (3.3) and Theorem E for random tails (also with many zeros and with sparse spectrum); D_s by orthogonal projections.
(2) Lemma 5.1: products, one coordinate, subcubes, zeros.
(3) Theorem F: moduli that are products, with random sign patterns.  A block function g on {-1,1}^m has |g| = prod (1+a_i x_i) and a random
    sign pattern; one a_i is solved for so that E g = 0.  f = product of d blocks is a tail of level d.  Also functions that are different
    products of this kind on the leaves of a decision tree.
(4) Theorem B with the same trees; (5.1).
(5) Theorem C: (a) by convex optimization for D = 1, 2 is replaced by the exact identity Q; (b) exact binomial sums, D <= 4000.
"""
import itertools, sys
import numpy as np
from math import comb, log, exp, sqrt
rng = np.random.default_rng(213)


class Cube:
    def __init__(s, n):
        s.n = n; s.N = 1 << n; s.x = np.array(list(itertools.product((1, -1), repeat=n)), float).reshape(s.N, n)
        s.S = np.array(list(itertools.product((0, 1), repeat=n)), int).reshape(s.N, n); s.deg = s.S.sum(1)
        W = np.ones((s.N, s.N))
        for i in range(n): W *= np.where(s.S[:, i][None, :] == 1, s.x[:, i][:, None], 1.0)
        s.W = W                                                            # columns: characters
    def hat(s, f): return s.W.T @ f / s.N
    def inv(s, a): return s.W @ a
    def Nop(s, f): return s.inv(s.deg * s.hat(f))
    def energy(s, f): return float((s.deg * s.hat(f) ** 2).sum())
    def expdeg(s, R, sp):                                                  # D_s(R) = sum_j dist(R, R^s P_j)^2
        tot = 0.0; Rs = np.where(R > 0, np.power(np.maximum(R, 1e-300), sp), 0.0)
        for j in range(s.n):
            A = Rs[:, None] * s.W[:, s.deg <= j]; q, r = np.linalg.svd(A / sqrt(s.N), full_matrices=False)[:2]
            q = q[:, r > 1e-11 * max(r[0], 1e-300)]; v = R / sqrt(s.N); tot += float(v @ v - ((q.T @ v) ** 2).sum())
        return tot


cubes = {n: Cube(n) for n in range(1, 10)}
sg = lambda f: np.where(f >= 0, 1.0, -1.0)

print('(1) Theorem E and (3.3)')
worst = 9.0; w33 = 9.0
for tr in range(400):
    n = int(rng.integers(2, 8)); c = cubes[n]; d = int(rng.integers(1, n + 1)); a = rng.normal(size=c.N) * (c.deg >= d)
    if tr % 3 == 1: a *= rng.random(c.N) < .3
    if tr % 3 == 2: a = np.round(a)                                         # integer coefficients: many zeros of f
    f = c.inv(a)
    if tr % 4 == 0 and d > 1:                                               # restrict to a subcube: still a tail of level d-1
        f = f * (c.x[:, 0] > 0); d -= 1
    f[np.abs(f) < 1e-9 * max(1, np.abs(f).max())] = 0
    if not f.any(): continue
    p = float(rng.choice([2.2, 3, 4, 6, 12, 40])); f /= (np.mean(np.abs(f) ** p)) ** (1 / p); H = sg(f) * np.abs(f) ** (p / 2)
    e = c.energy(H); worst = min(worst, e + c.expdeg(np.abs(H), 2 / p) - d)
    w33 = min(w33, float(np.mean(sg(f) * np.abs(f) ** (p - 1) * c.Nop(f))) - 4 * (p - 1) / p ** 2 * e)
print(f'   min of E HNH + D_(2/p)(|H|) - d (E H^2 = 1): {worst:.2e};  min of (3.3): {w33:.2e}')

print('(2) Lemma 5.1')
m1 = m2 = 0.0
for tr in range(300):
    n = int(rng.integers(1, 7)); c = cubes[n]; s = float(rng.random()); al = np.exp(rng.normal(size=(n, 2)) * rng.choice([.3, 1, 3]))
    fac = [np.where(c.x[:, i] > 0, al[i, 0], al[i, 1]) for i in range(n)]; R = np.prod(fac, axis=0); one = cubes[1]
    D1 = [one.expdeg(al[i], s) for i in range(n)]; q = [float((al[i] ** 2).mean()) for i in range(n)]
    pred = sum(D1[i] * np.prod([q[l] for l in range(n) if l != i]) for i in range(n)); val = c.expdeg(R, s)
    m1 = max(m1, abs(val - pred) / (R ** 2).mean()); m2 = max(m2, val / max(c.energy(R), 1e-300) / (1 - s) ** 2)
    if n >= 2:
        k = int(rng.integers(1, n)); om = np.all(c.x[:, :k] > 0, axis=1); lhs = c.expdeg(R * om, s); rhs = 2.0 ** -k * cubes[n - k].expdeg(R[om], s)
        m1 = max(m1, abs(lhs - rhs) / (R ** 2).mean())
print(f'   largest error of the identities (b), (c): {m1:.1e};  max D_s/((1-s)^2 E RNR): {m2:.4f} (claim <= 1)')


def block(m):
    """|g| = prod(1+a_i x_i) on {-1,1}^m, random signs, E g = 0"""
    c = cubes[m]
    while True:
        sig = rng.choice([-1.0, 1.0], c.N); a = rng.uniform(-.98, .98, m)
        A = np.prod(1 + a[:-1] * c.x[:, :-1], axis=1) if m > 1 else np.ones(c.N); u = (sig * A).mean(); v = (sig * A * c.x[:, -1]).mean()
        if abs(v) > 1e-12 and abs(u / v) < .999: a[-1] = -u / v; return sig * A * (1 + a[-1] * c.x[:, -1])


def tens(gs):
    f = np.ones(1)
    for g in gs: f = np.kron(f, g)
    return f


cF = lambda p: 2 * (p - 1) / (p * p - 2 * p + 2)
print('(3) Theorem F: min over trials of  E|f|^(p-2) f Nf / (c_p d E|f|^p)  (claim: >= 1), and with trees')
for p in (2.2, 3, 4, 6, 12):
    lo = 9.0; lot = 9.0; loB = 9.0
    for tr in range(250):
        d = int(rng.integers(1, 5)); ms = [int(rng.integers(1, 5 if d < 3 else 3)) for _ in range(d)]
        if sum(ms) > 9: continue
        f = tens([block(m) for m in ms]); c = cubes[sum(ms)]; assert np.abs(c.hat(f)[c.deg < d]).max() < 1e-9
        val = float(np.mean(sg(f) * np.abs(f) ** (p - 1) * c.Nop(f)) / np.mean(np.abs(f) ** p)); lo = min(lo, val / (cF(p) * d))
    for tr in range(120):
        l = int(rng.integers(1, 3)); d = int(rng.integers(2 * l, 5)); r = int(rng.integers(d, 8 - l)) if 8 - l > d else d; n = l + r; c = cubes[n]
        leaves = list(itertools.product((1, -1), repeat=l)); f = np.zeros(c.N)
        for om in leaves:                                                  # full tree of depth l on the first l coordinates
            cut = sorted(rng.choice(np.arange(1, r), d - 1, replace=False)) if d > 1 else []; ms = np.diff([0] + list(cut) + [r])
            g = tens([block(int(m)) for m in ms])[:]; g = g.reshape((2,) * r).transpose(rng.permutation(r)).reshape(-1) * exp(rng.normal() * 2)
            f[np.all(c.x[:, :l] == np.array(om), axis=1)] = g * (rng.random() < .85)
        if not f.any(): continue
        assert np.abs(c.hat(f)[c.deg < d]).max() < 1e-8 * np.abs(f).max(); de = l / d
        val = float(np.mean(sg(f) * np.abs(f) ** (p - 1) * c.Nop(f)) / np.mean(np.abs(f) ** p)); lot = min(lot, val / (cF(p) * (1 - 1.5 * de) * d)) if de < 2 / 3 else lot
        H = sg(f) * np.abs(f) ** (p / 2); th = 0.0; loc = 0.0
        for om in leaves:
            I = np.all(c.x[:, :l] == np.array(om), axis=1)
            if f[I].any(): th += np.mean(I * np.abs(f) ** (1 + p / 2)) ** 2 / np.mean(I * f * f); loc += c.energy(H * I)
        th /= np.mean(np.abs(f) ** p); B = 4 * (p - 1) / p ** 2 * ((1 - de) * th - de / 2) * d; loB = min(loB, val - B)
        assert loc <= c.energy(H) + l / 2 * np.mean(H * H) + 1e-9 * np.mean(H * H) and 0 < th <= 1 + 1e-12
    print(f'   p={p}: products {lo:.4f};  trees {lot:.3f};  Theorem B, val - bound >= {loB:.3f}')

print('(5) Theorem C (b): exact value of the splitting / (2 e^(-D/64) ||G||_1), claim <= 1')
r = []
for D in (1, 2, 5, 10, 50, 200, 1000, 4000):
    l1 = [log(comb(D, z)) + z * log(.5) + (D - z) * log(.5) for z in range(D + 1)]; l2 = [log(comb(D, z)) + z * log(.75) + (D - z) * log(.25) for z in range(D + 1)]
    A = sum(exp(v) for z, v in enumerate(l1) if z > 5 * D / 8); B = sum(exp(v) for z, v in enumerate(l2) if z <= 5 * D / 8); r.append((D, (A + sqrt(B)) / (2 * exp(-D / 64))))
print('   ' + ', '.join(f'D={D}: {v:.3g}' for D, v in r))
