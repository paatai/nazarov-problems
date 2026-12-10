"""The multipliers of cert_red_sym.txt in closed form (as displayed in the report), checked exactly.

For {i,j,k} = {1,2,3}, sigma_i = kappa_i + 4 H_i:
  lambda[D*_i] = 8 A_i
  lambda[K_i]  = -4 a_i (w^j_i + w^k_i) - a_j (sigma_j + 4) - a_k (sigma_k + 4) - 8 d_i + 4 (kappa_j + 4) w^j_k + 4 (kappa_k + 4) w^k_j
  lambda[L_ij] = -16 kappa_j A_j + 64 d_k - 256 (1 + w^i_j + w^j_k + w^k_i)
  lambda[C_ij] = 4 a_j sigma_j + 16 a_j (1 + w^i_k) + 16 d_i + 16 kappa_k w^k_i + 64 w^i_j w^j_k + 64 w^i_k   (all six ordered
                 pairs; C_ji = -C_ij, so the net multiplier of C_ij, i<j, is lambda[C_ij] - lambda[C_ji])
Checks: (1) these coincide with the multipliers printed in cert_red_sym.txt; (2) Q = sum lambda_r P_r has 677 terms, all
coefficients positive, and equals the Q printed in the file.
"""
import sympy as sp
from system import a, w, z, d, k, H, A, PAIRS, jk, other
from lp_basis import basis_eqs, GENS

B = basis_eqs()
for (i, j) in PAIRS:
    if i > j:
        B[f'C{i}{j}'] = -B[f'C{j}{i}']
sig = {i: k[i] + 4 * H(i) for i in (1, 2, 3)}
lam = {}
for i in (1, 2, 3):
    j, kk = jk(i)
    lam[f'Dst{i}'] = 8 * A(i)
    lam[f'K{i}'] = (-4 * a[i] * (w[(j, i)] + w[(kk, i)]) - a[j] * (sig[j] + 4) - a[kk] * (sig[kk] + 4) - 8 * d[i]
                    + 4 * (k[j] + 4) * w[(j, kk)] + 4 * (k[kk] + 4) * w[(kk, j)])
for (i, j) in PAIRS:
    kk = other(i, j)
    lam[f'L{i}{j}'] = -16 * k[j] * A(j) + 64 * d[kk] - 256 * (1 + w[(i, j)] + w[(j, kk)] + w[(kk, i)])
    lam[f'C{i}{j}'] = (4 * a[j] * sig[j] + 16 * a[j] * (1 + w[(i, kk)]) + 16 * d[i] + 16 * k[kk] * w[(kk, i)]
                       + 64 * w[(i, j)] * w[(j, kk)] + 64 * w[(i, kk)])
ns = {str(g): g for g in GENS}
filelam, Qfile = {}, None
lines = open('cert_red_sym.txt').read().splitlines()
for t, line in enumerate(lines):
    if line.startswith('lambda['):
        name, expr = line[len('lambda['):].split('] = ')
        filelam[name] = sp.sympify(expr, locals=ns)
    if line.startswith('# Q'):
        Qfile = sp.sympify(lines[t + 1], locals=ns)
same = all(sp.expand(lam[n] - filelam[n]) == 0 for n in filelam) and set(lam) == set(filelam)
print('(1) closed-form multipliers coincide with the file:', same)
Q = sp.expand(sum(lam[n] * B[n] for n in lam))
cf = sp.Poly(Q, *GENS).coeffs()
print(f'(2) Q: {len(cf)} terms, min coefficient {min(cf)}, max {max(cf)}, all positive: {min(cf) > 0}, '
      f'equals file Q: {sp.expand(Q - Qfile) == 0}')
nterms = sum(len(sp.Add.make_args(sp.expand(lam[n]))) for n in lam)
print('total number of multiplier terms:', nterms)
