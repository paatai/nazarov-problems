"""Lemmas 1, 2, 3 of constructor_A2.md on random origin-symmetric polytopes in R^3 that are eps-round, eps <= 1/10.
K = {x: |<x,v_i>| <= 1}.  Pointwise tests at random directions; own code of the audit."""
import numpy as np
from scipy.spatial import HalfspaceIntersection
rng = np.random.default_rng(5)
n = 3


def unit(X):
    return X / np.linalg.norm(X, axis=-1, keepdims=True)


def polytope(m, spread):
    """m pairs of facets at distances exp(-spread*U) from 0, directions spread by repulsion"""
    v = unit(rng.normal(size=(m, 3)))
    for _ in range(200):
        d = v[:, None] - v[None]; s = v[:, None] + v[None]
        r1 = np.sum(d ** 2, -1) + np.eye(m) + 1e-3; r2 = np.sum(s ** 2, -1) + 1e-3
        v = unit(v + 0.3 / m * ((d / r1[..., None] ** 1.5).sum(1) + (s / r2[..., None] ** 1.5).sum(1)))
    h = np.exp(-spread * rng.random(m))
    A = np.vstack([v, -v]); b = np.concatenate([h, h])
    V = HalfspaceIntersection(np.hstack([A, -b[:, None]]), np.zeros(3)).intersections
    return A / b[:, None], V          # K = {x: A x <= 1}, vertices V


used, emax, emin = 0, 0.0, 1.0
tot = dict(l1a=1e9, l2=1e9, l2theta=1e9, l3=1e9, e_ratio=1e9)
for trial in range(60):
    m = int(rng.integers(14, 90))
    A, V = polytope(m, 0.05 * rng.random())
    R = np.linalg.norm(V, axis=1).max(); r = 1 / np.linalg.norm(A, axis=1).max()
    c = np.sqrt(R * r); V = V / c; A = A * c
    eps = np.log(R / r) / 2
    if eps > 0.1:
        continue
    used += 1; emax = max(emax, eps); emin = min(emin, eps)
    lognorm = lambda x: np.log(np.max(x @ A.T, axis=1))          # -phi
    logh = lambda x: np.log(np.max(x @ V.T, axis=1))             # psi
    An = unit(A)
    # Lemma 1(a), Lemma 2: at random w
    w = unit(rng.normal(size=(20000, 3)))
    i = np.argmax(w @ A.T, axis=1); u = An[i]
    X = w * np.exp(-lognorm(w))[:, None]
    cosal = np.sum(w * u, 1); tan2 = 1 / cosal ** 2 - 1
    tot['l1a'] = min(tot['l1a'], np.min(5 * eps - tan2))
    Th = unit(X + u)
    gap = logh(Th) + lognorm(Th)
    tot['l2'] = min(tot['l2'], np.min(gap - tan2 / 7))
    for scale in (1e-3, 1e-2, 0.1, 0.5, 2.0):       # pairs at different distances, also across edges
        w2 = unit(w + scale * rng.normal(size=w.shape))
        i2 = np.argmax(w2 @ A.T, axis=1)
        Th2 = unit(w2 * np.exp(-lognorm(w2))[:, None] + An[i2])
        tot['l2theta'] = min(tot['l2theta'], np.min(np.linalg.norm(Th - Th2, axis=1) / np.linalg.norm(w - w2, axis=1)))
    e = np.mean(logh(w) + lognorm(w)); g2 = np.mean(tan2)
    tot['e_ratio'] = min(tot['e_ratio'], e / g2)
    # Lemma 3(b): u random, X(u) = vertex
    U = w[:1200]; XU = V[np.argmax(U @ V.T, axis=1)]
    b_minus_a = logh(U) + lognorm(U)
    for th in (0.02, 0.1, 0.2, 0.24):
        S = (np.arange(240) + 0.5) / 240 * (1 - th / 2)
        I = np.zeros(len(U))
        for s in S:
            x = unit((1 - s) * U + s * XU)
            k = np.argmax(x @ A.T, axis=1)
            I += 1 / np.sum(x * An[k], 1) ** 2 - 1
        I *= (1 - th / 2) / 240
        rhs = np.exp(4 * eps) / (2 * (1 - 3 * th) * (1 - th)) * I
        # quadrature error of the midpoint rule for piecewise smooth integrands: allow 1%
        tot['l3'] = min(tot['l3'], np.min((rhs * 1.01 + 1e-9 - b_minus_a)))
print(f"{used} polytopes with eps in [{emin:.3f}, {emax:.3f}]")
print("smallest value of 5 eps - tan^2(alpha)                         ", tot['l1a'])
print("smallest value of (psi-phi)(Theta(w)) - |grad phi(w)|^2/7      ", tot['l2'])
print("smallest value of |Theta(w1)-Theta(w2)|/|w1-w2| (claim >= 1/7)  ", tot['l2theta'])
print("smallest value of right side minus left side of (3.1)          ", tot['l3'])
print("smallest value of e(K)/||grad phi||^2 (claim >= 7^-3 = %.5f)   " % 7 ** -3., tot['e_ratio'])
