"""Finite matching system of Pi^2 K = c K for type (P_3), normalized atoms p_i = e_i.

K = Z + C_1 + C_2 + C_3 + sum_i s_i [-e_i, e_i],  C_i in E_i = e_i^perp.
Data:  s_i, a_i = |C_i|, w[i][j] = h_{C_i}(e_j) (i != j), z_i = h_Z(e_i), zeta_i = |Z|E_i + C_i|, c.
Equations (constructor_C.md, Section 2):
  (A_i)  c s_i = 16 s_i^2 zeta_i + 16 s_i (A_j nu_ij + A_k nu_ik) + 4 A_j A_k
  (L_ij) kappa_i w^i_j = (zeta_k - a_k) + 4 w^j_i nu_kj + 4 s_i z_j
  (D_i)  c z_i = sig_i^2 a_i - 16 s_i^2 zeta_i + 16 sig_i (s_k nu_ki w^i_j + s_j nu_ji w^i_k) + 64 s_j s_k nu_ki nu_ji
with A_i = a_i + 4 s_j w^i_k + 4 s_k w^i_j + 4 s_j s_k, nu_ij = z_j + w^i_j, H_i = z_i + w^j_i + w^k_i + s_i,
sig_i = c/(4 A_i), kappa_i = sig_i - 4 H_i.
"""
import itertools

import numpy as np

IDX = [0, 1, 2]


def others(i):
    j, k = [x for x in IDX if x != i]
    return j, k


def unpack(x):
    c = x[0]
    a = x[1:4]
    w = np.zeros((3, 3))
    pos = 4
    for i in IDX:
        for j in IDX:
            if i != j:
                w[i, j] = x[pos]
                pos += 1
    z = x[pos:pos + 3]
    zeta = x[pos + 3:pos + 6]
    return c, a, w, z, zeta


def derived(c, a, w, z, zeta, s):
    A = np.zeros(3)
    H = np.zeros(3)
    for i in IDX:
        j, k = others(i)
        A[i] = a[i] + 4 * s[j] * w[i, k] + 4 * s[k] * w[i, j] + 4 * s[j] * s[k]
        H[i] = z[i] + w[j, i] + w[k, i] + s[i]
    nu = np.zeros((3, 3))
    for i in IDX:
        for j in IDX:
            if i != j:
                nu[i, j] = z[j] + w[i, j]
    sig = c / (4 * A)
    kap = sig - 4 * H
    return A, H, nu, sig, kap


def residuals(x, s=np.ones(3)):
    c, a, w, z, zeta = unpack(x)
    A, H, nu, sig, kap = derived(c, a, w, z, zeta, s)
    r = []
    for i in IDX:
        j, k = others(i)
        # (A_i)
        r.append(c * s[i] - (16 * s[i] ** 2 * zeta[i] + 16 * s[i] * (A[j] * nu[i, j] + A[k] * nu[i, k])
                             + 4 * A[j] * A[k]))
    for i in IDX:
        for j in IDX:
            if i == j:
                continue
            k = 3 - i - j
            # (L_ij)
            r.append(kap[i] * w[i, j] - ((zeta[k] - a[k]) + 4 * w[j, i] * nu[k, j] + 4 * s[i] * z[j]))
    for i in IDX:
        j, k = others(i)
        # (D_i)
        r.append(c * z[i] - (sig[i] ** 2 * a[i] - 16 * s[i] ** 2 * zeta[i]
                             + 16 * sig[i] * (s[k] * nu[k, i] * w[i, j] + s[j] * nu[j, i] * w[i, k])
                             + 64 * s[j] * s[k] * nu[k, i] * nu[j, i]))
    return np.array(r)


def realizability(x, s=np.ones(3)):
    """returns list of constraint values that must be > 0 (or >= 0)."""
    c, a, w, z, zeta = unpack(x)
    A, H, nu, sig, kap = derived(c, a, w, z, zeta, s)
    g = []
    for i in IDX:
        j, k = others(i)
        g.append(4 * w[i, j] * w[i, k] - a[i])          # |C_i| <= 4 w_j w_k
        g.append(zeta[i] - a[i])                         # zeta_i > a_i
        g.append(4 * nu[i, j] * nu[i, k] - zeta[i])      # |Z|E_i + C_i| <= 4 nu_ij nu_ik
    return np.array(g)


if __name__ == "__main__":
    # sanity: the cube (a = w = z = zeta = 0) solves the system with c = 64 (degenerate, not of type P_3)
    x0 = np.zeros(16)
    x0[0] = 64.0
    print("cube residuals", residuals(x0))
