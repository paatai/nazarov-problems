"""Finite (P_3) system of constructor_C.md, Prop. 2.2 (s_i = 1), in exact symbolic form, plus reformulations.

Variables: c, a_i, w^i_j (i != j), z_i, d_i (zeta_i = a_i + d_i).  Indices 0,1,2.
Residual convention: every residual is (right side) - (left side) of the displayed equation or as stated, and
vanishes on solutions.
"""
import sympy as sp

I3 = (0, 1, 2)
c = sp.Symbol('c', positive=True)
a = sp.symbols('a0:3', positive=True)
z = sp.symbols('z0:3', positive=True)
d = sp.symbols('d0:3', positive=True)
kap = sp.symbols('k0:3', positive=True)
W = {(i, j): sp.Symbol(f'w{i}{j}', positive=True) for i in I3 for j in I3 if i != j}
WLIST = [W[(0, 1)], W[(0, 2)], W[(1, 0)], W[(1, 2)], W[(2, 0)], W[(2, 1)]]


def oth(i):
    j, k = [x for x in I3 if x != i]
    return j, k


def third(i, j):
    return 3 - i - j


def w(i, j):
    return W[(i, j)]


def A(i):
    j, k = oth(i)
    return a[i] + 4 * w(i, j) + 4 * w(i, k) + 4


def H(i):
    j, k = oth(i)
    return z[i] + w(j, i) + w(k, i) + 1


def nu(i, j):
    return z[j] + w(i, j)


def zeta(i):
    return a[i] + d[i]


# ---------------- constructor C's original system (variables c, a, w, z, d) ----------------
def sigma_c(i):
    return c / (4 * A(i))


def kappa_c(i):
    return sigma_c(i) - 4 * H(i)


def res_A(i):
    """(A_i): c = 16 zeta_i + 16 (A_j nu_ij + A_k nu_ik) + 4 A_j A_k ; residual RHS - LHS."""
    j, k = oth(i)
    return 16 * zeta(i) + 16 * (A(j) * nu(i, j) + A(k) * nu(i, k)) + 4 * A(j) * A(k) - c


def res_L(i, j):
    """(L_ij): kappa_i w^i_j = d_k + 4 w^j_i nu_kj + 4 z_j ; residual LHS - RHS."""
    k = third(i, j)
    return kappa_c(i) * w(i, j) - (d[k] + 4 * w(j, i) * nu(k, j) + 4 * z[j])


def res_D(i):
    """(D_i): c z_i = sig^2 a_i - 16 zeta_i + 16 sig (nu_ki w^i_j + nu_ji w^i_k) + 64 nu_ki nu_ji ; RHS - LHS."""
    j, k = oth(i)
    s = sigma_c(i)
    return (s ** 2 * a[i] - 16 * zeta(i) + 16 * s * (nu(k, i) * w(i, j) + nu(j, i) * w(i, k))
            + 64 * nu(k, i) * nu(j, i) - c * z[i])


ORDERED = [(i, j) for i in I3 for j in I3 if i != j]
C_RESIDUALS = [res_A(i) for i in I3] + [res_L(i, j) for (i, j) in ORDERED] + [res_D(i) for i in I3]
C_VARS = [c] + list(a) + WLIST + list(z) + list(d)


# ---------------- kappa-formulation: variables kappa_i (>0), a, w, z, d; all polynomial ----------------
def sigma_k(i):
    return kap[i] + 4 * H(i)


def p_(i):
    j, k = oth(i)
    return a[j] + 4 * w(j, k)


def q_(i):
    j, k = oth(i)
    return a[k] + 4 * w(k, j)


def Kres(i):
    """(A_i) with c := 4 A_i (kappa_i + 4 H_i):  residual = RHS(A_i) - c, polynomial."""
    j, k = oth(i)
    cc = 4 * A(i) * sigma_k(i)
    return 16 * zeta(i) + 16 * (A(j) * nu(i, j) + A(k) * nu(i, k)) + 4 * A(j) * A(k) - cc


def Cres(i, j):
    """consistency of c: A_i sigma_i - A_j sigma_j."""
    return A(i) * sigma_k(i) - A(j) * sigma_k(j)


def Lres(i, j):
    """(L_ij) in the form kappa_i w^i_j = d_k + 4 z_j (1 + w^j_i) + 4 w^j_i w^k_j ; residual LHS - RHS."""
    k = third(i, j)
    return kap[i] * w(i, j) - d[k] - 4 * z[j] * (1 + w(j, i)) - 4 * w(j, i) * w(k, j)


def Dres(i):
    """(D_i) divided by nothing, with c = 4 A_i sigma_i; cancellation-free form (D''_i):
    a_i(sig^2-16) + 16 sig (w^k_i w^i_j + w^j_i w^i_k) + 64 w^k_i w^j_i - 16 d_i - z_i(16 kappa_i + 64 + 4 a_i sig)."""
    j, k = oth(i)
    s = sigma_k(i)
    return (a[i] * (s ** 2 - 16) + 16 * s * (w(k, i) * w(i, j) + w(j, i) * w(i, k)) + 64 * w(k, i) * w(j, i)
            - 16 * d[i] - z[i] * (16 * kap[i] + 64 + 4 * a[i] * s))


def Evres(i):
    """support evaluation h_{Pi^2K}(e_i) = c H_i, in the d-free form
    kappa_i X_i = 16 H_i (p+q) + 4 p q + 16 H_i (w^i_k q + w^i_j p),  X_i = 16 H_i - sig_i a_i - 4 (w^i_k q + w^i_j p);
    residual RHS - LHS."""
    j, k = oth(i)
    p, q = p_(i), q_(i)
    X = 16 * H(i) - sigma_k(i) * a[i] - 4 * (w(i, k) * q + w(i, j) * p)
    return 16 * H(i) * (p + q) + 4 * p * q + 16 * H(i) * (w(i, k) * q + w(i, j) * p) - kap[i] * X


K_VARS = list(kap) + list(a) + WLIST + list(z) + list(d)


def subs_c_to_kappa():
    """substitution c -> 4 A_0 sigma_0 is not symmetric; instead we check identities with c kept and
    kappa_i := c/(4A_i) - 4 H_i."""
    return {kap[i]: kappa_c(i) for i in I3}
