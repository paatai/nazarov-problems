# Curated by Paata Ivanisvili
"""Zonal functionals around an axis e of minimal radius r_* (n=4).  a_j = <X U_j(u.e)>, X=f-1.
Weights W = xi^(2p) (1-xi^2)^q >= 0.  Exact rational coefficients
   M_j = <W U_j>/<W>            (so <X W>/<W> = sum_{j>=2} M_j a_j)
   S_j = <W'' part>:  N_j(D) = D*M_j - R_j,  R_j = int P'' U_j / int P,  P = sin^2 W   (needs q>=1)."""
import sys
from flint import fmpq, fmpq_poly, fmpz
from functools import lru_cache


@lru_cache(None)
def U(j):
    """U_j as polynomial in xi"""
    if j == 0: return fmpq_poly([1])
    if j == 1: return fmpq_poly([0, 2])
    return 2 * fmpq_poly([0, 1]) * U(j - 1) - U(j - 2)


@lru_cache(None)
def mom(a):
    """int_0^pi cos^a phi sin^2 phi dphi / (pi/2), a even"""
    # int cos^a sin^2 = int cos^a - int cos^(a+2);  int_0^pi cos^(2k) = pi (2k-1)!!/(2k)!!
    def w(k):
        r = fmpq(1)
        for i in range(1, k + 1): r *= fmpq(2 * i - 1, 2 * i)
        return r
    return 2 * (w(a // 2) - w(a // 2 + 1)) if a % 2 == 0 else fmpq(0)


def pint(p):
    """<p(xi)> on the 3-sphere"""
    return sum((p[i] * mom(i) for i in range(0, p.degree() + 1, 2)), fmpq(0))


@lru_cache(None)
def Wpoly(p, q):
    xi = fmpq_poly([0, 1])
    return xi ** (2 * p) * (1 - xi * xi) ** q


@lru_cache(None)
def Mrow(p, q):
    """dict j -> M_j, j=2..2(p+q)"""
    W = Wpoly(p, q); w0 = pint(W)
    return {j: pint(W * U(j)) / w0 for j in range(2, 2 * (p + q) + 1, 2)}


@lru_cache(None)
def Rrow(p, q):
    """R_j = int_0^pi P''(phi) U_j / int P, P = sin^2 phi W(cos phi), q>=1.
    For P=F(xi): P'' = (1-xi^2)F'' - xi F'.  P''/sin^2 is a polynomial."""
    assert q >= 1
    xi = fmpq_poly([0, 1])
    F = (1 - xi * xi) * Wpoly(p, q)
    G = (1 - xi * xi) * F.derivative().derivative() - xi * F.derivative()
    Gq = G // (1 - xi * xi)
    assert Gq * (1 - xi * xi) == G
    w0 = pint(Wpoly(p, q))
    assert pint(Gq) == 0
    return {j: pint(Gq * U(j)) / w0 for j in range(2, 2 * (p + q) + 1, 2)}


if __name__ == "__main__":
    # orthonormality and the statements of the text, small check
    for i in range(0, 12, 2):
        for j in range(0, 12, 2):
            assert pint(U(i) * U(j)) == (1 if i == j else 0)
    print("U_j orthonormal: ok")
    print({j: float(v.p) / float(v.q) for j, v in Mrow(3, 1).items()})
    print({j: float(v.p) / float(v.q) for j, v in Rrow(3, 1).items()})
