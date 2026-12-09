#!/usr/bin/env python3
"""Numerical check of the top-degree identity used for R4 (d = 3).

For Y in H_L (real), V_Y(u) = int_{C_u} (d_u Y)^2 ds - (1/2pi) (int_{C_u} d_u Y ds)^2 lies in
H_0 + H_2 + ... + H_{2L}, and its H_{2L}-component is
        pi_{2L} V_Y = kappa_L * pi_{2L}(Y^2),   kappa_L = 2 pi L^2 (P_{2L-2}(0) - P_{L-1}(0)^2).
Also checked: int_{C_u} d_u Y ds = 2 pi L P_{L-1}(0) Y(u), and that lower-degree terms of an odd phi do not
change the top component.  Real harmonic polynomials are generated as Re sum_j c_j (zeta_j . x)^L with
isotropic zeta_j (zeta.zeta = 0), which are harmonic.
Run:  nice -n 10 python3 check_R4_topdegree.py
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_legendre


def random_isotropic(rng):
    a = rng.normal(size=3)
    b = rng.normal(size=3)
    a /= np.linalg.norm(a)
    b -= np.dot(b, a) * a
    b /= np.linalg.norm(b)
    return a + 1j * b


class Harm:
    """Real harmonic homogeneous polynomial of degree L."""

    def __init__(self, L, rng, J=8):
        self.L = L
        self.z = np.array([random_isotropic(rng) for _ in range(J)])  # (J,3)
        self.c = rng.normal(size=J) + 1j * rng.normal(size=J)

    def val(self, X):
        return np.real(((X @ self.z.T) ** self.L) @ self.c)

    def grad(self, X):
        w = self.c * self.L * (X @ self.z.T) ** (self.L - 1)  # (...,J)
        return np.real(w @ self.z)


class Sum:
    def __init__(self, parts):
        self.parts = parts

    def val(self, X):
        return sum(p.val(X) for p in self.parts)

    def grad(self, X):
        return sum(p.grad(X) for p in self.parts)


def frames(U):
    A = np.where(np.abs(U[:, :1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    E1 = A - np.sum(A * U, 1)[:, None] * U
    E1 /= np.linalg.norm(E1, axis=1)[:, None]
    E2 = np.cross(U, E1)
    return E1, E2


def V_and_mean(Y, U, Nth=96):
    E1, E2 = frames(U)
    th = 2 * np.pi * np.arange(Nth) / Nth
    W = np.cos(th)[None, :, None] * E1[:, None, :] + np.sin(th)[None, :, None] * E2[:, None, :]
    du = np.einsum('mnk,mk->mn', Y.grad(W), U)
    mean_int = 2 * np.pi * du.mean(1)  # int_{C_u} d_u Y ds
    V = 2 * np.pi * np.mean(du ** 2, 1) - mean_int ** 2 / (2 * np.pi)
    return V, mean_int


def sphere_quad(Nz=24, Nphi=64):
    z, wz = leggauss(Nz)
    phi = 2 * np.pi * np.arange(Nphi) / Nphi
    Z, PH = np.meshgrid(z, phi, indexing='ij')
    R = np.sqrt(1 - Z ** 2)
    X = np.stack([R * np.cos(PH), R * np.sin(PH), Z], -1).reshape(-1, 3)
    w = (wz[:, None] * np.full(Nphi, 2 * np.pi / Nphi)[None, :]).reshape(-1)
    return X, w


def proj(n, gvals, Q, w, U):
    """pi_n g at the points U, via the zonal kernel (2n+1)/(4pi) P_n(<u,v>)."""
    K = eval_legendre(n, U @ Q.T)
    return (2 * n + 1) / (4 * np.pi) * K @ (w * gvals)


def main():
    rng = np.random.default_rng(2026)
    Q, w = sphere_quad()
    U = rng.normal(size=(12, 3))
    U /= np.linalg.norm(U, axis=1)[:, None]
    P0 = lambda n: eval_legendre(n, 0.0)
    for L in [1, 2, 3, 4, 5, 7]:
        Y = Harm(L, rng)
        VQ, _ = V_and_mean(Y, Q)
        VU, mU = V_and_mean(Y, U)
        kappa = 2 * np.pi * L ** 2 * (P0(2 * L - 2) - P0(L - 1) ** 2)
        lhs = proj(2 * L, VQ, Q, w, U)
        rhs = kappa * proj(2 * L, Y.val(Q) ** 2, Q, w, U)
        mean_err = np.max(np.abs(mU - 2 * np.pi * L * P0(L - 1) * Y.val(U)))
        above = max(np.max(np.abs(proj(n, VQ, Q, w, U))) for n in range(2 * L + 1, 2 * L + 5))
        odd_comp = max(np.max(np.abs(proj(n, VQ, Q, w, U))) for n in range(1, 2 * L, 2))
        rec = sum(proj(n, VQ, Q, w, U) for n in range(0, 2 * L + 1, 2))
        print(f"L={L}: kappa_L={kappa:+.10f} (={kappa/np.pi:+.6f} pi)  max|pi_2L V - kappa pi_2L(Y^2)|="
              f"{np.max(np.abs(lhs-rhs)):.2e}  (scale {np.max(np.abs(rhs)):.2e})")
        print(f"      mean formula err={mean_err:.2e};  max comps of V in degrees 2L+1..2L+4: {above:.2e};"
              f"  odd-degree comps <2L: {odd_comp:.2e};  reconstruction err={np.max(np.abs(rec-VU)):.2e}")
    # odd non-homogeneous phi = Y5 + Y3 + Y1: top component unchanged, V non-constant
    Y5, Y3, Y1 = Harm(5, rng), Harm(3, rng), Harm(1, rng)
    phi = Sum([Y5, Y3, Y1])
    VQ, _ = V_and_mean(phi, Q)
    k5 = 2 * np.pi * 25 * (P0(8) - P0(4) ** 2)
    lhs = proj(10, VQ, Q, w, U)
    rhs = k5 * proj(10, Y5.val(Q) ** 2, Q, w, U)
    print(f"phi=Y5+Y3+Y1: max|pi_10 V_phi - kappa_5 pi_10(Y5^2)| = {np.max(np.abs(lhs-rhs)):.2e} "
          f"(scale {np.max(np.abs(rhs)):.2e});  osc(V_phi) on quadrature grid = {VQ.max()-VQ.min():.3e}")
    phi1 = Sum([Harm(1, rng), Harm(1, rng)])
    VQ1, _ = V_and_mean(phi1, Q)
    print(f"phi in H1: max|V_phi| = {np.max(np.abs(VQ1)):.2e}")
    # exact rational values of P_{2L-2}(0) - P_{L-1}(0)^2 for odd L
    from fractions import Fraction
    from math import comb
    def P0ex(n):
        if n % 2:
            return Fraction(0)
        j = n // 2
        return Fraction((-1) ** j * comb(2 * j, j), 4 ** j)
    print("exact kappa_L/(2 pi L^2) for odd L:",
          [(L, str(P0ex(2 * L - 2) - P0ex(L - 1) ** 2)) for L in range(1, 16, 2)])


if __name__ == "__main__":
    main()
