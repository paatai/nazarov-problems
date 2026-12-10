"""Reduced form of the finite (P_3) system (constructor_C.md, Section 2), s_i = 1.

Parameters: w (6, the half-widths w^i_j), z (3), c.  The six (L_ij) are linear in (kappa, d, z):
   kappa_i w^i_j - d_k = R_ij := 4 w^j_i (z_j + w^k_j) + 4 s_i z_j.
Subtracting (L_ij) - (L_ji) gives a 3x3 linear system for kappa; then d_k = kappa_i w^i_j - R_ij.
kappa_i = c/(4 A_i) - 4 H_i  gives  A_i, hence a_i;  zeta_i = a_i + d_i.
Remaining equations: (A_i), (D_i)  (6 equations in 10 unknowns -> 4-dimensional solution set).
"""
import numpy as np

S = np.ones(3)
PAIRS = [(0, 1), (1, 2), (2, 0)]


def third(i, j):
    return 3 - i - j


def unpack(p):
    w = np.zeros((3, 3))
    idx = 0
    for i in range(3):
        for j in range(3):
            if i != j:
                w[i, j] = p[idx]
                idx += 1
    z = np.asarray(p[6:9])
    c = p[9]
    return w, z, c


def solve_all(p, s=S):
    """returns dict of all derived quantities, or None if singular."""
    w, z, c = unpack(p)
    R = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            if i != j:
                k = third(i, j)
                R[i, j] = 4 * w[j, i] * (z[j] + w[k, j]) + 4 * s[i] * z[j]
    M = np.zeros((3, 3))
    rhs = np.zeros(3)
    for r, (i, j) in enumerate(PAIRS):
        M[r, i] += w[i, j]
        M[r, j] -= w[j, i]
        rhs[r] = R[i, j] - R[j, i]
    if abs(np.linalg.det(M)) < 1e-300:
        return None
    kap = np.linalg.solve(M, rhs)
    d = np.zeros(3)
    d2 = np.zeros(3)
    for (i, j) in PAIRS:
        k = third(i, j)
        d[k] = kap[i] * w[i, j] - R[i, j]
        d2[k] = kap[j] * w[j, i] - R[j, i]
    H = np.array([z[i] + sum(w[l, i] for l in range(3) if l != i) + s[i] for i in range(3)])
    A = c / (4 * (kap + 4 * H))
    a = np.zeros(3)
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        a[i] = A[i] - 4 * (s[j] * w[i, k] + s[k] * w[i, j] + s[j] * s[k])
    zeta = a + d
    nu = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            if i != j:
                nu[i, j] = z[j] + w[i, j]
    sig = c / (4 * A)
    res = []
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        lhsA = c * s[i]
        rhsA = 16 * s[i] ** 2 * zeta[i] + 16 * s[i] * (A[j] * nu[i, j] + A[k] * nu[i, k]) + 4 * A[j] * A[k]
        res.append((lhsA - rhsA) / (abs(lhsA) + abs(rhsA)))
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        lhsD = c * z[i]
        rhsD = (sig[i] ** 2 * a[i] - 16 * s[i] ** 2 * zeta[i]
                + 16 * sig[i] * (s[k] * nu[k, i] * w[i, j] + s[j] * nu[j, i] * w[i, k])
                + 64 * s[j] * s[k] * nu[k, i] * nu[j, i])
        res.append((lhsD - rhsD) / (abs(lhsD) + abs(sig[i] ** 2 * a[i]) + abs(16 * s[i] ** 2 * zeta[i])
                                    + abs(rhsD) + 1e-300))
    feas = {
        "kappa": kap, "d": d, "a": a, "zeta": zeta, "A": A, "H": H, "sig": sig,
        "box_C": np.array([4 * w[i, [x for x in range(3) if x != i][0]] * w[i, [x for x in range(3) if x != i][1]]
                           - a[i] for i in range(3)]),
        "box_N": np.array([4 * nu[i, [x for x in range(3) if x != i][0]] * nu[i, [x for x in range(3) if x != i][1]]
                           - zeta[i] for i in range(3)]),
        "NL_gt_G": sig ** 2 * a - 16 * s ** 2 * zeta,
    }
    return np.array(res), feas


def feasibility_margin(f):
    """min over all constraints that must be > 0, each made dimensionless."""
    m = []
    m += list(f["kappa"] / (np.abs(f["kappa"]) + f["H"]))
    m += list(f["d"] / (np.abs(f["d"]) + np.abs(f["a"]) + 1e-300))
    m += list(f["a"] / (np.abs(f["a"]) + f["A"]))
    m += list(f["box_C"] / (np.abs(f["box_C"]) + np.abs(f["a"]) + 1e-300))
    m += list(f["box_N"] / (np.abs(f["box_N"]) + np.abs(f["zeta"]) + 1e-300))
    m += list(f["NL_gt_G"] / (np.abs(f["NL_gt_G"]) + 16 * np.abs(f["zeta"]) + 1e-300))
    return min(m), m
