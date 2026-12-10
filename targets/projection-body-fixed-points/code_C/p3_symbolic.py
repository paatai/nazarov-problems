"""Symbolic checks for constructor_C.md, Section 2 (type (P_3), normalized p_i = e_i).

1. The bookkeeping identity behind (L_ij):  S_k - A_k - 4 s_j nu_ji = d_k + 4 w^j_i nu_kj + 4 s_i z_j + 4 H_i w^i_j.
2. The support evaluation h_{Pi^2 K}(e_i) = c H_i (constructor B, Prop. 9.3) equals (D_i)+(A_i)+(L_ji)+(L_ki)
   (given the line matchings), i.e. it is not an independent condition.
3. Near the cube: second-order expansion of (L_ij) and (D_j) and the resulting contradiction 2 w^j_i w^k_j / s_i = 0.
"""
import json
import os

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
I3 = [0, 1, 2]
s = sp.symbols('s0:3', positive=True)
a = sp.symbols('a0:3', positive=True)
z = sp.symbols('z0:3', positive=True)
zeta = sp.symbols('zeta0:3', positive=True)
c = sp.symbols('c', positive=True)
W = {}
for i in I3:
    for j in I3:
        if i != j:
            W[(i, j)] = sp.symbols(f'w{i}{j}', positive=True)


def oth(i):
    return [x for x in I3 if x != i]


def A(i):
    j, k = oth(i)
    return a[i] + 4 * s[j] * W[(i, k)] + 4 * s[k] * W[(i, j)] + 4 * s[j] * s[k]


def H(i):
    j, k = oth(i)
    return z[i] + W[(j, i)] + W[(k, i)] + s[i]


def nu(i, j):
    return z[j] + W[(i, j)]


def t(i, j):
    k = 3 - i - j
    return s[j] + W[(k, j)]


def S(i):
    j, k = oth(i)
    return zeta[i] + 4 * t(i, j) * nu(i, k) + 4 * t(i, k) * nu(i, j) + 4 * t(i, j) * t(i, k)


out = {}
# 1. bookkeeping identity
res1 = []
for i in I3:
    for j in I3:
        if i == j:
            continue
        k = 3 - i - j
        lhs = S(k) - A(k) - 4 * s[j] * nu(j, i)
        rhs = (zeta[k] - a[k]) + 4 * W[(j, i)] * nu(k, j) + 4 * s[i] * z[j] + 4 * H(i) * W[(i, j)]
        res1.append(sp.expand(lhs - rhs))
out['identity_L'] = [str(r) for r in res1]

# 2. support evaluation = (D_i)+(A_i)+(L_ji)+(L_ki)
sig = [c / (4 * A(i)) for i in I3]
res2 = []
for i in I3:
    j, k = oth(i)
    # Pi K | E_i = sig_i J_i C_i + X_ij I_j + X_ik I_k  with X_ij = A_j + h_{G_k}(e_j) = A_j + 4 s_k nu_ki
    Xij = A(j) + 4 * s[k] * nu(k, i)
    Xik = A(k) + 4 * s[j] * nu(j, i)
    area = sig[i] ** 2 * a[i] + 4 * Xij * sig[i] * W[(i, j)] + 4 * Xik * sig[i] * W[(i, k)] + 4 * Xij * Xik
    Ev = c * H(i) - area                                   # = 0 is the support evaluation
    Di = c * z[i] - (sig[i] ** 2 * a[i] - 16 * s[i] ** 2 * zeta[i]
                     + 16 * sig[i] * (s[k] * nu(k, i) * W[(i, j)] + s[j] * nu(j, i) * W[(i, k)])
                     + 64 * s[j] * s[k] * nu(k, i) * nu(j, i))
    Ai = c * s[i] - (16 * s[i] ** 2 * zeta[i] + 16 * s[i] * (A(j) * nu(i, j) + A(k) * nu(i, k)) + 4 * A(j) * A(k))
    # line matching on E_j evaluated at e_i: c w^j_i = 4 A_j h_{N^L_j}(e_k) and h_{N^L_j}(e_k) = S_k - A_k - 4 s_i nu_ij
    Lji = c * W[(j, i)] - 4 * A(j) * (S(k) - A(k) - 4 * s[i] * nu(i, j))
    Lki = c * W[(k, i)] - 4 * A(k) * (S(j) - A(j) - 4 * s[i] * nu(i, k))
    # the line matching on E_i (shape) was used in 'area'; the h_{N^L_i} at e_j,e_k equal sig_i w^i_k, sig_i w^i_j
    # Ev should equal Di + Ai + Lji + Lki modulo the two evaluations of the E_i line matching:
    Lij_eval = sig[i] * W[(i, j)] - (S(k) - A(k) - 4 * s[j] * nu(j, i))
    Lik_eval = sig[i] * W[(i, k)] - (S(j) - A(j) - 4 * s[k] * nu(k, i))
    # identity: Ev - Di - Ai - Lji - Lki = -4 A_j Lij_eval - 4 A_k Lik_eval
    comb = sp.simplify(sp.expand((Ev - (Di + Ai + Lji + Lki) + 4 * A(j) * Lij_eval + 4 * A(k) * Lik_eval)
                                 * A(i) ** 2))
    res2.append(str(sp.factor(comb)))
out['ev_minus_combination'] = res2

# 3. near-cube expansion
eps = sp.symbols('epsilon', positive=True)
W1 = {key: sp.symbols(f'W{key[0]}{key[1]}', positive=True) for key in W}
subs = {}
for key in W:
    subs[W[key]] = eps * W1[key]
z2 = sp.symbols('Z0:3')
a2 = sp.symbols('alpha0:3', positive=True)
for i in I3:
    subs[z[i]] = eps ** 2 * z2[i]
    subs[a[i]] = eps ** 2 * a2[i]
    subs[zeta[i]] = eps ** 2 * a2[i] + eps ** 3 * sp.symbols(f'r{i}')   # zeta_i - a_i = O(eps^3)
csym = 64 * s[0] * s[1] * s[2]
# c from (A_0) to first order is symmetric; use the exact c from (A_i) consistently by solving (A_0) for c
res3 = {}
for j in I3:
    i, k = oth(j)
    for (ii, kk) in [(i, k), (k, i)]:
        # (L_{ii j}) solved for z_j:  4 s_ii z_j = kappa_ii w^ii_j - d_kk - 4 w^j_ii nu_kk j
        pass
# Solve the first-order kappa from (A_i): kappa_i = c/(4A_i) - 4H_i with c from (A_i)
kap_expr = {}
for i in I3:
    j, k = oth(i)
    c_i = (16 * s[i] ** 2 * zeta[i] + 16 * s[i] * (A(j) * nu(i, j) + A(k) * nu(i, k)) + 4 * A(j) * A(k)) / s[i]
    kap = c_i / (4 * A(i)) - 4 * H(i)
    ser = sp.series(kap.subs(subs), eps, 0, 2).removeO()
    kap_expr[i] = sp.simplify(ser / eps)
res3['kappa_first_order'] = {str(i): str(sp.factor(kap_expr[i])) for i in I3}
# second-order z_j from (L_ij) and from (D_j)
zL = {}
zD = {}
for j in I3:
    for i in oth(j):
        k = 3 - i - j
        # (L_ij): kappa_i w^i_j = d_k + 4 w^j_i nu_kj + 4 s_i z_j  ->  at order eps^2
        expr = (kap_expr[i] * eps) * (eps * W1[(i, j)]) - 4 * (eps * W1[(j, i)]) * (eps * W1[(k, j)])
        zL[(i, j)] = sp.simplify(sp.expand(expr / eps ** 2) / (4 * s[i]))
    i, k = oth(j)
    # (D_j) at order eps^2 with sigma_j = 4 s_j, c = 64 s_i s_j s_k, sigma_j^2 a_j - 16 s_j^2 zeta_j = O(eps^3)
    rhs = 16 * (4 * s[j]) * (s[i] * W1[(i, j)] * W1[(j, k)] + s[k] * W1[(k, j)] * W1[(j, i)]) \
        + 64 * s[i] * s[k] * W1[(k, j)] * W1[(i, j)]
    zD[j] = sp.simplify(rhs / csym)
res3['z_from_L'] = {f'{i}{j}': str(zL[(i, j)]) for (i, j) in zL}
res3['z_from_D'] = {str(j): str(zD[j]) for j in zD}
res3['D_minus_L'] = {f'{i}{j}': str(sp.factor(sp.simplify(zD[j] - zL[(i, j)]))) for (i, j) in zL}
out['near_cube'] = res3

print(json.dumps(out, indent=1))
with open(os.path.join(HERE, 'p3_symbolic.json'), 'w') as fh:
    json.dump(out, fh, indent=1)
