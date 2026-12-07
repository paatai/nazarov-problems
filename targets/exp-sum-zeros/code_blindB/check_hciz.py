"""Sanity checks (evidence only) for the HCIZ criterion used in B1/B3.

G(x; lam) := E_U exp(i * sum_{j,k} x_j |U_jk|^2 lam_k)   (U Haar on U(n))
HCIZ:      det[e^{i lam_k x_j}] = Delta(i x) Delta(lam) G(x; lam) / prod_{p<n} p!
with Delta(a) = prod_{j<k} (a_k - a_j).

Also checks E T = 0 and E|T|^2 = n^2 s_x^2 s_lam^2 / (n^2 - 1) for centred x.
"""
import numpy as np
import mpmath as mp
from math import factorial

rng = np.random.default_rng(12345)


def haar_unitary(n, size):
    z = (rng.standard_normal((size, n, n)) + 1j * rng.standard_normal((size, n, n))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    d = np.diagonal(r, axis1=1, axis2=2)
    ph = d / np.abs(d)
    return q * ph[:, None, :]


def vdm(a):
    n = len(a)
    out = mp.mpc(1)
    for j in range(n):
        for k in range(j + 1, n):
            out *= (a[k] - a[j])
    return out


def G_det(x, lam):
    n = len(x)
    M = mp.matrix(n, n)
    for j in range(n):
        for k in range(n):
            M[j, k] = mp.exp(1j * lam[k] * x[j])
    c = 1
    for p in range(1, n):
        c *= factorial(p)
    return c * mp.det(M) / (vdm([1j * xx for xx in x]) * vdm(lam))


def G_mc(x, lam, size=400000):
    n = len(x)
    U = haar_unitary(n, size)
    W = np.abs(U) ** 2
    T = np.einsum('j,sjk,k->s', np.array(x), W, np.array(lam))
    return np.mean(np.exp(1j * T)), T


mp.mp.dps = 40
for n in (2, 3, 4):
    x = rng.standard_normal(n) + 1j * rng.standard_normal(n)
    x = x - x.mean()
    x = 0.7 * x / np.sqrt(np.mean(np.abs(x) ** 2))
    lam = rng.uniform(-1, 1, n) + 1j * rng.uniform(-1, 1, n)
    lam = lam / max(1.0, np.max(np.abs(lam)))
    gd = complex(G_det([mp.mpc(v) for v in x], [mp.mpc(v) for v in lam]))
    gm, T = G_mc(list(x), list(lam))
    s2 = np.mean(np.abs(x) ** 2)
    sl2 = np.mean(np.abs(lam - lam.mean()) ** 2)
    print(f"n={n}: G(det)={gd:.5f}  G(MC)={gm:.5f}  |diff|={abs(gd-gm):.1e}")
    print(f"      E T (MC) = {np.mean(T):.4f};  E|T|^2 MC = {np.mean(np.abs(T)**2):.5f}"
          f"  formula = {n*n*s2*sl2/(n*n-1):.5f}")
