# Curated by Paata Ivanisvili
"""Illustration of Lemmas 1 and 2 of blind_reconstruction_A.md (floating point, evidence only).

Plane domain with a square Dini, not Dini, boundary point: Omega = G(upper half disc), G'(z) = (log(1/z)+i pi/2)^c, so the boundary angle at
distance r from 0 is about +-c pi/(2 log(1/r)); u = Im G^{-1}(w)^l vanishes on the boundary (times R^{d-2}: an example in R^d, sign changes along {0} x R^{d-2}).
At p=0, r_i=2^{-i}: m^2 = r^{-2} int_{B_r} u^2; L_j, U_j = norms of the projections of u(r.) in L^2(B_1) onto odd harmonic polynomials of degree <=j and
onto the complement; e_l = dist to degree l.  Expected: |N(r_i)-(2l+2)log2| ~ 1/i (sum diverges), e_l ~ 1/i (sum of squares converges),
rho_{l-1}=L_{l-1}/U_{l-1} and 1/rho_l=U_l/L_l both O(flatness)."""
import numpy as np


def G_of(z, c, n=400):
    """G(z)=int_0^z (log(1/s)+i pi/2)^c ds = z int_0^inf e^{-x}(log(1/z)+x+i pi/2)^c dx (s=z e^{-x})"""
    x, w = np.polynomial.laguerre.laggauss(24)
    return z * ((np.log(1 / z)[..., None] + x + 1j * np.pi / 2) ** c @ w)


def data(c, l, r, nr=60, na=90, jmax=6):
    # polar coordinates zeta = rho e^{i phi}; region |G|<r; |G| ~ rho L^c is monotone in rho
    ph, wp = np.polynomial.legendre.leggauss(na); ph = (ph + 1) * np.pi / 2; wp = wp * np.pi / 2
    lo, hi = np.full(na, r * 1e-3), np.full(na, r * 5.)
    for _ in range(45):
        mid = np.sqrt(lo * hi); big = np.abs(G_of(mid * np.exp(1j * ph), c)) > r; hi = np.where(big, mid, hi); lo = np.where(big, lo, mid)
    R = lo; x, w = np.polynomial.legendre.leggauss(nr); x = (x + 1) / 2; w = w / 2
    rho = R[None, :] * x[:, None]; z = rho * np.exp(1j * ph[None, :]); g = G_of(z, c) / r; dG = (np.log(1 / z) + 1j * np.pi / 2) ** c
    dA = (w[:, None] * R[None, :]) * rho * wp[None, :] * np.abs(dG) ** 2 / r ** 2; u = np.imag(z ** l) / r ** l
    m2 = np.sum(u ** 2 * dA); up = g.imag > 0; comp = []
    for j in range(1, jmax + 1):                     # orthonormal basis of odd harmonic polynomials on B_1^+: Im w^j, norm^2 = pi/(4(j+1))
        comp.append(np.sum(u * np.imag(g ** j) * up * dA) / np.sqrt(np.pi / (4 * (j + 1))))
    return m2, np.array(comp)


if __name__ == '__main__':
    for c, l in ((.3, 2), (-.3, 2), (.3, 3)):
        print("c=%g l=%d" % (c, l)); prev = None; s1 = s2 = 0
        for i in range(4, 61, 4):
            r = 2. ** -i; m2, a = data(c, l, r); m2b, _ = data(c, l, r / 2)
            N = np.log(4 * 4. ** l * m2 / m2b); L2 = np.cumsum(a ** 2); e = np.sqrt(max(m2 - a[l - 1] ** 2, 0) / m2); low = np.sqrt(L2[l - 2] / (m2 - L2[l - 2])); hig = np.sqrt((m2 - L2[l - 1]) / L2[l - 1])
            dev = N - (2 * l + 2) * np.log(2); flat = abs(c) * np.pi / 2 / (i * np.log(2))
            print("  i=%2d flatness %.4f  N-(2l+2)log2 = %+.4f  e_l=%.4f  rho_{l-1}=%.4f  1/rho_l=%.4f | e_l/flatness %.3f  dev/flatness %+.3f" % (i, flat, dev, e, low, hig, e / flat, dev / flat))
