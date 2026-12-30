# Curated by Paata Ivanisvili
"""Brute-force test of the exact algebra of the interior position (forms of algebra.py, model.py, caps.py): explicit trace-free tensors in dimension n=3,4 and exact quadrature on the sphere.
T_j (j=4,6,8,10,12,14,16) = STF moments of the signed density f=1+sum of harmonics; T_2=0."""
import sys, itertools, math, numpy as np
sys.path.insert(0, '/tmp/w65/rel/interior/code')
import algebra as al, model as mo, caps as ca
from flint import fmpq, arb
def F(x): return float(x.p)/float(x.q) if isinstance(x, fmpq) else float(x.mid()) if isinstance(x, arb) else float(x)
def sphere(n, deg):
    """nodes, weights (mean 1) exact for polynomials of degree <=deg on S^{n-1}"""
    if n == 2:
        m = deg+1; a = 2*np.pi*(np.arange(m)+.37)/m; return np.stack([np.cos(a), np.sin(a)], 1), np.ones(m)/m
    from scipy.special import roots_gegenbauer
    x, w = roots_gegenbauer(deg//2+1, (n-2)/2); w = w/w.sum(); P, W = sphere(n-1, deg)
    r = np.sqrt(1-x*x); N = np.concatenate([np.concatenate([np.full((len(P), 1), xi), ri*P], 1) for xi, ri in zip(x, r)]); return N, np.concatenate([wi*W for wi in w])
def monos(n, j): return [m for m in itertools.product(range(j+1), repeat=n) if sum(m) == j]
class Pol:
    """homogeneous polynomial of degree j as dictionary of coefficients; full symmetric tensor on demand"""
    def __init__(s, n, j, c): s.n, s.j, s.c = n, j, c
def harmonic(n, j, rng, k=6):
    """random harmonic polynomial of degree j: sum of Re (v.x)^j with isotropic complex v; returned as symmetric tensor T_j (trace-free)"""
    T = 0
    for _ in range(k):
        a = rng.normal(size=n); b = rng.normal(size=n); b -= a*(a @ b)/(a @ a); b *= np.linalg.norm(a)/np.linalg.norm(b); v = (a+1j*b)/np.linalg.norm(a); t = np.array(1+0j)
        for _ in range(j): t = np.multiply.outer(t, v)
        T = T+(t*rng.normal()).real
    return T
