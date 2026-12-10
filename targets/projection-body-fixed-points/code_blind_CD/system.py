"""The finite system of R2 for type (P3), rebuilt from the structure of Pi K and Pi^2 K.

Variables (all positive at a putative solution):
  c, a_i = |C_i|, w[i][j] = h_{C_i}(e_j) (i != j), z_i = h_Z(e_i), d_i = |Y_i + C_i| - |C_i|,
  k_i = kappa_i = sigma_i - 4 H_i  (kappa_i > 0 is proved in R2).
Derived:
  A_i = a_i + 4 w^i_j + 4 w^i_k + 4,  H_i = z_i + w^j_i + w^k_i + 1,  nu_{ij} = z_j + w^i_j,
  zeta_i = a_i + d_i,  sigma_i = c/(4 A_i)  (equivalently sigma_i = kappa_i + 4 H_i when kappa is a variable).
"""
import sympy as sp

c = sp.Symbol('c', positive=True)
a = {i: sp.Symbol(f'a{i}', positive=True) for i in (1, 2, 3)}
z = {i: sp.Symbol(f'z{i}', positive=True) for i in (1, 2, 3)}
d = {i: sp.Symbol(f'd{i}', positive=True) for i in (1, 2, 3)}
k = {i: sp.Symbol(f'k{i}', positive=True) for i in (1, 2, 3)}
w = {(i, j): sp.Symbol(f'w{i}{j}', positive=True) for i in (1, 2, 3) for j in (1, 2, 3) if i != j}

PAIRS = [(i, j) for i in (1, 2, 3) for j in (1, 2, 3) if i != j]


def other(i, j):
    return 6 - i - j


def jk(i):
    return [m for m in (1, 2, 3) if m != i]


def A(i):
    j, kk = jk(i)
    return a[i] + 4 * w[(i, j)] + 4 * w[(i, kk)] + 4


def H(i):
    j, kk = jk(i)
    return z[i] + w[(j, i)] + w[(kk, i)] + 1


def nu(i, j):
    return z[j] + w[(i, j)]


def zeta(i):
    return a[i] + d[i]


def sigma_k(i):
    """sigma_i with kappa_i as a variable."""
    return k[i] + 4 * H(i)


# ---------------- original rational form (unknowns c,a,w,z,d) ----------------
def sigma_c(i):
    return c / (4 * A(i))


def kappa_c(i):
    return sigma_c(i) - 4 * H(i)


def eqA(i):
    j, kk = jk(i)
    return c - (16 * zeta(i) + 16 * (A(j) * nu(i, j) + A(kk) * nu(i, kk)) + 4 * A(j) * A(kk))


def eqL_c(i, j):
    kk = other(i, j)
    return kappa_c(i) * w[(i, j)] - (d[kk] + 4 * w[(j, i)] * nu(kk, j) + 4 * z[j])


def eqD_c(i):
    j, kk = jk(i)
    s = sigma_c(i)
    return c * z[i] - (s**2 * a[i] - 16 * zeta(i) + 16 * s * (nu(kk, i) * w[(i, j)] + nu(j, i) * w[(i, kk)])
                       + 64 * nu(kk, i) * nu(j, i))


def cleared_original():
    """The 12 equations with denominators cleared (polynomials in c,a,w,z,d)."""
    eqs = {}
    for i in (1, 2, 3):
        eqs[f'A{i}'] = sp.expand(eqA(i))
    for (i, j) in PAIRS:
        eqs[f'L{i}{j}'] = sp.expand(sp.cancel(eqL_c(i, j) * 4 * A(i)))
    for i in (1, 2, 3):
        eqs[f'D{i}'] = sp.expand(sp.cancel(eqD_c(i) * 16 * A(i)**2))
    return eqs


# ---------------- kappa form (unknowns c,a,w,z,d,k) ----------------
def kappa_form():
    """15 polynomial equations: E0_i (definition of kappa_i), A_i, L_ij, D_i (sigma_i = k_i + 4H_i)."""
    eqs = {}
    for i in (1, 2, 3):
        eqs[f'E{i}'] = sp.expand(c - 4 * A(i) * sigma_k(i))
    for i in (1, 2, 3):
        eqs[f'A{i}'] = sp.expand(eqA(i))
    for (i, j) in PAIRS:
        kk = other(i, j)
        eqs[f'L{i}{j}'] = sp.expand(k[i] * w[(i, j)] - (d[kk] + 4 * w[(j, i)] * nu(kk, j) + 4 * z[j]))
    for i in (1, 2, 3):
        j, kk = jk(i)
        s = sigma_k(i)
        eqs[f'D{i}'] = sp.expand(c * z[i] - (s**2 * a[i] - 16 * zeta(i)
                                             + 16 * s * (nu(kk, i) * w[(i, j)] + nu(j, i) * w[(i, kk)])
                                             + 64 * nu(kk, i) * nu(j, i)))
    return eqs


ALLVARS_K = [c] + [a[i] for i in (1, 2, 3)] + [w[p] for p in PAIRS] + [z[i] for i in (1, 2, 3)] \
    + [d[i] for i in (1, 2, 3)] + [k[i] for i in (1, 2, 3)]
ALLVARS_ORIG = ALLVARS_K[:-3]
