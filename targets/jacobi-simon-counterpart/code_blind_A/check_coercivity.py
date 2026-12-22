# Curated by Paata Ivanisvili
"""Stress test of the coercivity estimates (Theorem 10 and its P5 version), evidence only.

Minimize H_A(x)/||x||_4^4 over N-periodic sequences with |x_j| <= lam (x = lam tanh u), many random starts.
P2, P5 predict a positive lower bound uniform in small lam; for a quadruple interior zero (P3) the
quotient must become small with lam.
Also: A = 2-x (simple zero at 2, not >= 0 on R): H_A for x_j = -eps j^{-1/3} grows like eps^3/2 log n.
"""
import numpy as np
from numpy.polynomial import polynomial as P
from numpy.polynomial import chebyshev as Ch
from scipy.optimize import minimize
from check_cubic import d_coeffs, H_A

rng = np.random.default_rng(5)
S = 90  # sites, so 180 indices


def setup(A):
    dd = d_coeffs(A)
    m = (len(dd) - 1) // 2
    a0 = -dd[m]
    # Phi = sum d_k/k T_k (T_k(z+1/z)=z^k+z^-k) ; as numpy Chebyshev series in x/2: T_k = 2 cheb_k(x/2)
    phi = np.zeros(m + 1)
    for k in range(1, m + 1):
        phi[k] = 2 * dd[m + k] / k
    return phi, Ch.chebder(phi) / 2, a0


def H_and_grad(x, data):
    phi, dphi, a0 = data
    p = 1 + x[0::2] / 2  # bond (n-1,n), periodic
    q = x[1::2]
    J = np.diag(q)
    i = np.arange(S)
    J[i, i - 1] += p
    J[i - 1, i] += p
    w, U = np.linalg.eigh(J)
    k = 2 * np.cos(2 * np.pi * np.arange(S) / S)
    H = np.sum(Ch.chebval(w / 2, phi)) - np.sum(Ch.chebval(k / 2, phi)) - a0 * np.sum(np.log(p))
    D = (U * Ch.chebval(w / 2, dphi)) @ U.T
    g = np.empty_like(x)
    g[1::2] = np.diag(D)
    g[0::2] = 0.5 * (2 * D[i, i - 1] - a0 / p)
    return H, g


def quotient(u, lam, data):
    x = lam * np.tanh(u)
    H, g = H_and_grad(x, data)
    c = np.sum(x ** 4)
    R = H / c
    G = (g - R * 4 * x ** 3) / c
    return R, G * lam * (1 - np.tanh(u) ** 2)


def search(A, lam, freqs, starts=12):
    data = setup(A)
    best = np.inf
    j = np.arange(2 * S)
    for _ in range(starts):
        u = np.zeros(2 * S)
        for f in freqs:
            env = rng.normal() + rng.normal() * np.cos(2 * np.pi * j / (2 * S) * rng.integers(1, 9) + rng.uniform(0, 6))
            u += env * np.cos(f * j + rng.uniform(0, 6))
        u = np.clip(u, -2, 2)
        r = minimize(quotient, u, args=(lam, data), jac=True, method="L-BFGS-B", options={"maxiter": 1500})
        best = min(best, r.fun)
    return best


if __name__ == "__main__":
    lin = lambda r: np.array([-r, 1.0])
    sq = lambda r: P.polymul(lin(r), lin(r))
    th = 2 * np.pi * 31 / (2 * S)
    x0 = 2 * np.cos(th)
    cases = {
        "P2: (x-x0)^2": (sq(x0), [th]),
        "P5: (x-2)^2": (sq(2), [0.0]),
        "P5: (x-2)^2 (x-x0)^2": (P.polymul(sq(2), sq(x0)), [0.0, th]),
        "P5: (x^2-4)^2 (x-x0)^2": (P.polymul(P.polymul(sq(2), sq(-2)), sq(x0)), [0.0, np.pi, th]),
        "P3: (x-x0)^4": (P.polymul(sq(x0), sq(x0)), [th]),
    }
    for name, (A, fr) in cases.items():
        print(name, "min quotient for lam=0.2,0.1,0.05:", ["%.5f" % search(A, l, fr) for l in (0.2, 0.1, 0.05)], flush=True)
    A = np.array([2.0, -1.0])
    for n in (100, 400, 1600):
        x = {j: -0.5 * (j - 3) ** (-1 / 3) for j in range(4, n)}
        print("A=2-x, n=%d, H=%.4f" % (n, H_A(A, x)))
