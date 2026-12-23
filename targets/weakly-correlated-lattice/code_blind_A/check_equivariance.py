# Curated by Paata Ivanisvili
"""Numerical check (evidence only) of the exact identities used in the blind reconstruction:
 (1.2) sigma(z+l) = eps(l) exp(conj(l) z + |l|^2/2) sigma(z) for the lattice sqrt(pi)(Z+iZ),
 Lemma 1: G[theta_l X](z) = G[X](z+l) for G = F/sigma, F = sum of magnetic translates (1.1).
White noise on the cell Q is replaced by finitely many random point masses; the identity is algebraic in them."""
import numpy as np
rng = np.random.default_rng(1)
sp = np.sqrt(np.pi)

def sigma(z, N=12):
    """sigma via the theta series: sigma(z) = C exp(z^2/2) theta_1(z/w | i), w = sqrt(pi) (here eta(w) = w, so eta z^2/(2w) = z^2/2)."""
    v = z / sp
    n = np.arange(-N, N)
    q = np.exp(-np.pi)
    s = np.sum((-1.0) ** n * np.exp(-np.pi * (n + 0.5) ** 2) * np.exp(1j * np.pi * (2 * n + 1) * v)) / 1j
    # derivative at 0 for the normalization sigma'(0) = 1
    d = np.sum((-1.0) ** n * np.exp(-np.pi * (n + 0.5) ** 2) * (1j * np.pi * (2 * n + 1) / sp)) / 1j
    return np.exp(z * z / 2) * s / d

def eps(a, b):
    return (-1.0) ** ((a * b + a + b) % 2)

R = 9
sites = [(a, b) for a in range(-R - 4, R + 5) for b in range(-R - 4, R + 5)]
m = 5
U = (rng.uniform(-sp / 2, sp / 2, m) + 1j * rng.uniform(-sp / 2, sp / 2, m))
W = {s: (rng.normal(size=m) + 1j * rng.normal(size=m)) for s in sites}
zero = np.zeros(m)

def F(z, shift=(0, 0), box=R):
    """F[theta_shift X](z), labels supported on |a|,|b| <= box in the original coordinates"""
    tot = 0
    for (a, b) in sites:
        A, B = a + shift[0], b + shift[1]
        if max(abs(A), abs(B)) > box:
            continue
        mu = sp * (a + 1j * b)
        w = W[(A, B)]
        tot += eps(a, b) * np.sum(np.exp(z * np.conj(mu) - abs(mu) ** 2 / 2 + (z - mu) * np.conj(U) - abs(U) ** 2 / 2) * w)
    return tot

err_s = err_G = 0
n_ok = 0
for _ in range(40):
    z = (rng.normal() + 1j * rng.normal())
    a, b = rng.integers(-2, 3, 2)
    l = sp * (a + 1j * b)
    err_s = max(err_s, abs(sigma(z + l) / (eps(a, b) * np.exp(np.conj(l) * z + abs(l) ** 2 / 2) * sigma(z)) - 1))
    G1 = F(z, (a, b)) / sigma(z)
    G0 = F(z + l) / sigma(z + l)
    e = abs(G1 / G0 - 1)
    assert np.isfinite(e) and np.isfinite(err_s), 'non-finite sample'
    err_G = max(err_G, e)
    n_ok += 1
print("samples, all finite:", n_ok)
print("max relative error of (1.2):", err_s)
print("max relative error of G[theta X](z) = G[X](z+l):", err_G)
