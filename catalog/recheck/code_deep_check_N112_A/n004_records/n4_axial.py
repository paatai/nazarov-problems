# Curated by Paata Ivanisvili
"""Axial data for n = 4 (main.tex l. 451-488): exact values of M_j and of the two parts of N_j = D_* M_j - S_j,
   M_j = int P U_j / int P,  S_j = int P'' U_j / int P,  P = sin^2 cos^(2p) sin^(2h),  j = 2,4,...,160.
P'' is computed in xi = cos(phi): P = Q(xi), P'' = (1-xi^2) Q'' - xi Q'."""
from flint import fmpq, fmpq_poly, fmpz
from functools import lru_cache
JM = 160

@lru_cache(None)
def cheb():
    """U_0..U_160 as fmpq_poly"""
    X = fmpq_poly([0, 1]); U = [fmpq_poly([1]), 2 * X]
    for j in range(2, JM + 1): U.append(2 * X * U[-1] - U[-2])
    return U

@lru_cache(None)
def mom(a):                      # (1/pi) int_0^pi xi^a dphi
    if a % 2: return fmpq(0)
    if a == 0: return fmpq(1)
    return mom(a - 2) * fmpq(a - 1, a)

def integ(p): return sum((p[i] * mom(i) for i in range(p.degree() + 1) if i % 2 == 0), fmpq(0))

@lru_cache(None)
def rows(p, h):
    """returns (M, S) lists over j = 2,4,...,160 (exact); zero beyond 2(p+h)"""
    X = fmpq_poly([0, 1]); one = fmpq_poly([1])
    Q = (one - X * X)**(h + 1) * X**(2 * p)
    d1 = Q.derivative(); d2 = d1.derivative()
    PP = (one - X * X) * d2 - X * d1
    U = cheb(); I0 = integ(Q); M, S = [], []
    for j in range(2, JM + 1, 2):
        if j > 2 * (p + h): M.append(fmpq(0)); S.append(fmpq(0)); continue
        M.append(integ(Q * U[j]) / I0); S.append(integ(PP * U[j]) / I0)
    return M, S

if __name__ == "__main__":
    import time
    t = time.time(); M, S = rows(3, 2); print([float(a) for a in M[:7]], [float(a) for a in S[:7]]); print(time.time() - t)
    t = time.time(); M, S = rows(40, 40); print([float(a) for a in M[:7]], [float(a) for a in S[:7]]); print(time.time() - t)
    # numerical cross-check by quadrature
    import numpy as np
    ph = (np.arange(200000) + .5) / 200000 * np.pi
    P = lambda f: np.sin(f)**2 * np.cos(f)**6 * np.sin(f)**4
    M, S = rows(3, 2); e = 1e-4; P2 = (P(ph + e) - 2 * P(ph) + P(ph - e)) / e**2
    for j in (2, 4, 10, 12): U = np.sin((j + 1) * ph) / np.sin(ph); print(j, (P(ph) * U).sum() / P(ph).sum(), float(M[j // 2 - 1]), (P2 * U).sum() / P(ph).sum(), float(S[j // 2 - 1]))
