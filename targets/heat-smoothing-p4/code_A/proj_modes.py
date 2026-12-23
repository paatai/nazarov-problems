# Curated by Paata Ivanisvili
# Projection principle in the plane for functions given by few rotation modes:
# f = sum F_{n,k} E_{n,k}, E_{n,k} orthonormal, level n, angular frequency k (k = n mod 2, |k| <= n), F_{n,-k} = conj F_{n,k}.
# For p = 2 and p = 4: is min_theta R_p(f_theta) <= R_p(f)?   usage: python3 proj_modes.py trials seed
import sys
import numpy as np
from math import comb
from scipy.special import roots_hermitenorm
trials, seed = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed)
NT = 360
ths = np.arange(NT) * np.pi / NT
phis = np.arange(64) * 2 * np.pi / 64
cache = {}
def modes(n):
    if n in cache: return cache[n]
    ks = np.arange(-n, n + 1, 2)
    B = np.array([np.sqrt(comb(n, a)) * np.cos(phis)**a * np.sin(phis)**(n - a) for a in range(n + 1)])  # (a, phi)
    E = np.zeros((len(ks), n + 1), complex)
    w2 = np.array([comb(n, (n - k) // 2) for k in ks]) / 2.0**n
    for i, k in enumerate(ks):
        E[i] = (B * np.exp(1j * k * phis)).mean(1) / np.sqrt(w2[i])
    cache[n] = (ks, w2, E)
    return cache[n]
def quad(D):
    Q = 2 * D + 2
    x, w = roots_hermitenorm(Q); w = w / w.sum()
    V = np.zeros((Q, D + 1)); V[:, 0] = 1; V[:, 1] = x
    for a in range(1, D): V[:, a + 1] = (x * V[:, a] - np.sqrt(a) * V[:, a - 1]) / np.sqrt(a + 1)
    return x, w, V
bad = {2: 0, 4: 0}; worst = {2: 0.0, 4: 0.0}; ex = {2: None, 4: None}; tot = 0
for t in range(trials):
    d = int(rng.integers(1, 4)); D = d + int(rng.integers(1, 4))
    x, w, V = quad(D)
    C = np.zeros((D + 1, D + 1)); c = np.zeros((NT, D + 1)); F2 = 0.0; Fn = 0.0; desc = {}
    for n in range(d, D + 1):
        if rng.random() < 0.25: continue
        ks, w2, E = modes(n)
        F = (rng.standard_normal(len(ks)) + 1j * rng.standard_normal(len(ks))) * (rng.random(len(ks)) < 0.45) * np.exp(rng.normal(0, 1))
        F = (F + np.conj(F[::-1])) / 2
        if not np.abs(F).any(): continue
        for i, k in enumerate(ks):
            if F[i] != 0: desc[(n, int(k))] = complex(np.round(F[i], 4))
        a_coef = np.real(F @ E)
        for a in range(n + 1): C[a, n - a] += a_coef[a]
        c[:, n] = np.real(np.exp(1j * np.outer(ths, ks)) @ (np.sqrt(w2) * F))
        F2 += (np.abs(F)**2).sum(); Fn += n * (np.abs(F)**2).sum()
    if F2 == 0: continue
    tot += 1
    A = np.arange(D + 1)
    f = V @ C @ V.T; g = V @ (C * (A[:, None] + A[None, :])) @ V.T; W = np.outer(w, w)
    R = {2: Fn / F2, 4: float((W * f**3 * g).sum() / (W * f**4).sum())}
    FF = c @ V.T; GG = (c * A) @ V.T
    d4 = (w * FF**4).sum(1); n4 = (w * FF**3 * GG).sum(1)
    d2 = (c**2).sum(1); n2 = (c**2 * A).sum(1)
    for p, num, den in ((2, n2, d2), (4, n4, d4)):
        ok = den > 1e-10 * den.max()
        m = (num[ok] / den[ok]).min()
        if m > R[p] + 1e-7:
            bad[p] += 1
            if m - R[p] > worst[p]: worst[p] = m - R[p]; ex[p] = (R[p], m, desc)
print("trials %d (levels between 1 and 6)" % tot)
for p in (2, 4):
    print("p=%d: violations %d, worst excess %.4f" % (p, bad[p], worst[p]))
    if ex[p]: print("   example: R(f) = %.5f, min_theta R(f_theta) = %.5f, modes %s" % ex[p])
