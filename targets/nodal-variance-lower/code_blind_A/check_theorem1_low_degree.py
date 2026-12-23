"""
Curated by Paata Ivanisvili

Deterministic tests of Theorem 1 and of the identities in its proof for n = 1 and n = 2 (no random numbers).

n = 1.  H_1 = {<xi,x>}, xi in R^3.  Every invariant functional is constant, but the second-moment identity
        E(Phi_w - 1 - Psi_w)^2 = int_{SO(3)} (cosh<w,gw> - 1 - <w,gw>^2/2) dg
        can be tested: Phi_w(u) = e^{-s^2/2} sinh(s r)/(s r), Psi_w = (s^2/6)(r^2 - 3), r = |xi| ~ chi_3,
        and the right-hand side is sinh(s^2)/s^2 - 1 - s^4/6.

n = 2.  H_2 = {x -> x^T A x : A symmetric, trace 0}, |u|^2 = (2/3) tr A^2.  In polar form
        A = r diag(cos p, cos(p - 2 pi/3), cos(p + 2 pi/3)) up to rotation, |u| = r ~ chi_5 and c = cos 3p is uniform
        on [-1,1].  F(u) = (tr A^3)^2/(tr A^2)^3 = c^2/6 is an invariant functional with E F = 1/18, Var F = 1/405.
        For shifts w = s diag(...)(angle p_w), zonal for p_w = 0 and non-zonal otherwise, compare
          (a) D_F(w) from the definition: E F(f+w) = int F(u) (2 pi)^{-5/2} exp(-|u-w|^2/2) du over R^5 in polar
              coordinates u = rho omega, omega in S^4 (product Gauss rule); neither the averaging over SO(3) nor the
              removal of the second chaos is used here,
          (b) D_F(w) = E (F - EF)(Phi_w - 1 - Psi_w), quadrature in (r, c) and over SO(3),
        and check  D_F(w)^2 / I(w) <= Var F = 1/405.

Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_theorem1_low_degree.py
"""
import itertools
import math

import numpy as np
from scipy.special import roots_jacobi

from check_denominator import kernel


def chi_nodes(d, m=80, rmax=12.0):
    x, w = np.polynomial.legendre.leggauss(m)
    r = (x + 1) / 2 * rmax
    w = w / 2 * rmax
    dens = r ** (d - 1) * np.exp(-r * r / 2) / (2 ** (d / 2 - 1) * math.gamma(d / 2))
    return r, w * dens


def degree_one():
    print("n = 1: E(Phi-1-Psi)^2 against sinh(s^2)/s^2 - 1 - s^4/6")
    r, w = chi_nodes(3, 160, 16.0)
    for s in (0.5, 1.0, 1.5, 2.0, 2.5):
        phi = math.exp(-s * s / 2) * np.sinh(s * r) / (s * r)
        psi = s * s / 6 * (r * r - 3)
        lhs = float(np.sum(w * (phi - 1 - psi) ** 2))
        rhs = math.sinh(s * s) / s ** 2 - 1 - s ** 4 / 6
        print(f"   s={s:3.1f}  {lhs:.12e}  {rhs:.12e}  relative difference {abs(lhs/rhs-1):.1e}")


def rotations(na=24, nb=24):
    """Haar quadrature; conjugation of diagonal matrices has period pi in the first and third Euler angle."""
    a = np.arange(na) * math.pi / na
    t, wt = np.polynomial.legendre.leggauss(nb)
    out, wei = [], []
    for al, (tb, wb), ga in itertools.product(a, zip(t, wt), a):
        cb, sb = tb, math.sqrt(1 - tb * tb)
        ca, sa, cg, sg = math.cos(al), math.sin(al), math.cos(ga), math.sin(ga)
        rz1 = np.array([[ca, -sa, 0], [sa, ca, 0], [0, 0, 1.0]])
        ry = np.array([[cb, 0, sb], [0, 1.0, 0], [-sb, 0, cb]])
        rz2 = np.array([[cg, -sg, 0], [sg, cg, 0], [0, 0, 1.0]])
        out.append(rz1 @ ry @ rz2)
        wei.append(wb / 2 / na / na)
    return np.array(out), np.array(wei)


def diag_shape(p):
    return np.array([math.cos(p), math.cos(p - 2 * math.pi / 3), math.cos(p + 2 * math.pi / 3)])


def basis():
    e = np.zeros((5, 3, 3))
    e[0] = np.diag([1, -1, 0]) / math.sqrt(2)
    e[1] = np.diag([1, 1, -2]) / math.sqrt(6)
    for i, (a, b) in enumerate([(0, 1), (0, 2), (1, 2)]):
        e[2 + i, a, b] = e[2 + i, b, a] = 1 / math.sqrt(2)
    return e * math.sqrt(1.5)            # orthonormal for <u,v> = (2/3) tr(AB)


def sphere4(m=22, mphi=44):
    """Product rule on S^4 (total mass 8 pi^2/3), exact for polynomials of degree < 44."""
    t1, a1 = roots_jacobi(m, 1.0, 1.0)
    t2, a2 = roots_jacobi(m, 0.5, 0.5)
    t3, a3 = np.polynomial.legendre.leggauss(m)
    ph = (np.arange(mphi) + 0.5) * 2 * math.pi / mphi
    T1, T2, T3, PH = np.meshgrid(t1, t2, t3, ph, indexing="ij")
    W = a1[:, None, None, None] * a2[None, :, None, None] * a3[None, None, :, None] * np.full(mphi, 2 * math.pi / mphi)
    s1, s2, s3 = np.sqrt(1 - T1 ** 2), np.sqrt(1 - T2 ** 2), np.sqrt(1 - T3 ** 2)
    pts = np.array([T1, s1 * T2, s1 * s2 * T3, s1 * s2 * s3 * np.cos(PH), s1 * s2 * s3 * np.sin(PH)])
    return pts.reshape(5, -1), W.ravel()


def functional(X):
    """F at coordinates X (5, M)."""
    E = basis()
    A = np.tensordot(X.T, E, axes=(1, 0))
    A2 = A @ A
    t2 = np.trace(A2, axis1=1, axis2=2)
    t3 = np.einsum("mij,mji->m", A2, A)
    return t3 ** 2 / t2 ** 3


def degree_two():
    print("n = 2: F = (tr A^3)^2/(tr A^2)^3, Var F = 1/405 = %.7f" % (1 / 405))
    g, wg = rotations()
    G2 = g ** 2                            # tr(g W g^T A) = sum_ij A_i G2_ij W_j for diagonal A, W
    r, wr = chi_nodes(5)
    c, wc = np.polynomial.legendre.leggauss(24)
    wc = wc / 2
    F = c ** 2 / 6
    print(f"   check of the polar form: E F = {np.sum(wc*F):.10f} (1/18 = {1/18:.10f}), Var = {np.sum(wc*F**2)-np.sum(wc*F)**2:.10f}")
    om, wom = sphere4()
    Fom = functional(om)
    E = basis()
    rho, wrho = np.polynomial.legendre.leggauss(120)
    rho, wrho = (rho + 1) / 2 * 16, wrho / 2 * 16

    def mean_shifted(coord):
        """E F(f+w) for w with coordinates coord."""
        bval = coord @ om
        s2 = float(coord @ coord)
        tot = 0.0
        for k in np.array_split(np.arange(om.shape[1]), 40):
            rad = np.exp(np.outer(bval[k], rho) - rho ** 2 / 2 - s2 / 2) @ (wrho * rho ** 4)
            tot += float(np.sum(wom[k] * Fom[k] * rad))
        return tot / (2 * math.pi) ** 2.5

    EF0 = mean_shifted(np.zeros(5))
    print(f"   quadrature over R^5: E F = {EF0:.12f}")
    for pw in (0.0, math.pi / 12, math.pi / 6):
        for s in (0.5, 1.0, 2.0, 3.0):
            W = s * diag_shape(pw)
            inner = (2 / 3) * np.einsum("i,gij,j->g", W, G2, W)
            I = float(np.sum(wg * kernel(inner)))
            Phi = np.zeros((r.size, c.size))
            for j, cj in enumerate(c):
                shape = diag_shape(math.acos(cj) / 3)
                b = (2 / 3) * np.einsum("i,gij,j->g", shape, G2, W)
                Phi[:, j] = math.exp(-s * s / 2) * (np.cosh(np.outer(r, b)) @ wg)
            Psi = s * s / 10 * (r * r - 5)
            T = Phi - 1 - Psi[:, None]
            second = float(wr @ (T ** 2) @ wc)
            Dcov = float(wr @ T @ (wc * (F - 1 / 18)))
            wc5 = np.array([(2 / 3) * np.trace(np.diag(W) @ E[i]) for i in range(5)])
            Ddir = mean_shifted(wc5) - EF0
            print(f"   p_w={pw:5.3f} s={s:3.1f}:  E(Phi-1-Psi)^2/I = {second/I:.8f}   D definition {Ddir: .8e}   D covariance {Dcov: .8e}"
                  f"   D^2/(I Var F) = {Dcov**2/I*405:.5f}")


if __name__ == "__main__":
    degree_one()
    degree_two()
