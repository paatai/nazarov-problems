"""Exact checks of the hand-derived identities used in the reconstruction (sympy, rational arithmetic).

(1) D*_i:  D_i - z_i*E_i  =  -(LHS* - RHS*), where
      LHS* = sigma_i a_i (k_i + 4w^j_i + 4w^k_i + 4) + 16 sigma_i (w^k_i w^i_j + w^j_i w^i_k) + 64 w^k_i w^j_i,
      RHS* = 16 a_i + 16 d_i + 16 k_i z_i + 64 z_i.
(2) T_i (support of Pi^2 K at e_i, i.e. |Pi K | E_i| = c H_i) is a combination of E_i, A_i, D_i, L_ij, L_ji, L_ik, L_ki,
    and has the form  k_i (16 H_i - sigma_i a_i) = 4 sigma_i (w^i_j al_ij + w^i_k al_ik) + 16 H_i (al_ij + al_ik) + 4 al_ij al_ik,
    al_ij = a_j + 4 w^j_k.
"""
import sympy as sp
from system import *

eqs = kappa_form()
ok = True
for i in (1, 2, 3):
    j, kk = jk(i)
    s = sigma_k(i)
    lhs = s * a[i] * (k[i] + 4 * w[(j, i)] + 4 * w[(kk, i)] + 4) + 16 * s * (w[(kk, i)] * w[(i, j)] + w[(j, i)] * w[(i, kk)]) \
        + 64 * w[(kk, i)] * w[(j, i)]
    rhs = 16 * a[i] + 16 * d[i] + 16 * k[i] * z[i] + 64 * z[i]
    diff = sp.expand(eqs[f'D{i}'] - z[i] * eqs[f'E{i}'] + (lhs - rhs))
    print(f'(1) D*_{i}:', 'OK' if diff == 0 else diff)
    ok &= diff == 0

# (2) total support at e_i.  Pi K | E_i = P_i + X_ij [-e_j,e_j] + X_ik [-e_k,e_k], P_i = sigma_i J_i C_i,
#     X_ij = 4 nu_{ki} + A_j  (segment along e_j),  X_ik = 4 nu_{ji} + A_k.
for i in (1, 2, 3):
    j, kk = jk(i)
    s = sigma_k(i)
    Xij = 4 * nu(kk, i) + A(j)
    Xik = 4 * nu(j, i) + A(kk)
    # h_{P_i}(e_k) = s * w^i_j, h_{P_i}(e_j) = s * w^i_k; area of P + X_j seg_j + X_k seg_k:
    area = s**2 * a[i] + 4 * Xij * s * w[(i, j)] + 4 * Xik * s * w[(i, kk)] + 4 * Xij * Xik
    T = sp.expand(area - 4 * A(i) * s * H(i))      # c H_i with c = 4 A_i sigma_i
    al_ij = a[j] + 4 * w[(j, kk)]
    al_ik = a[kk] + 4 * w[(kk, j)]
    Tform = sp.expand(-(k[i] * (16 * H(i) - s * a[i])) + 4 * s * (w[(i, j)] * al_ij + w[(i, kk)] * al_ik)
                      + 16 * H(i) * (al_ij + al_ik) + 4 * al_ij * al_ik)
    print(f'(2a) T_{i} has the stated form:', 'OK' if sp.expand(T - Tform) == 0 else sp.expand(T - Tform))
    ok &= sp.expand(T - Tform) == 0
    # express T as combination: T = (D_i - z_i E_i) + (A_i - E_i) + ... ; solve for unknown constant multipliers
    # of the L-equations by linear algebra on coefficients.
    cands = {
        'Ei': eqs[f'E{i}'], 'Ai': eqs[f'A{i}'], 'Di': eqs[f'D{i}'],
        'zEi': sp.expand(z[i] * eqs[f'E{i}']),
        'wjiEi': sp.expand(w[(j, i)] * eqs[f'E{i}']), 'wkiEi': sp.expand(w[(kk, i)] * eqs[f'E{i}']),
        'wjiEj': sp.expand(w[(j, i)] * eqs[f'E{j}']), 'wkiEk': sp.expand(w[(kk, i)] * eqs[f'E{kk}']),
        'Lij': eqs[f'L{i}{j}'], 'Lji': eqs[f'L{j}{i}'], 'Lik': eqs[f'L{i}{kk}'], 'Lki': eqs[f'L{kk}{i}'],
        'AjLij': sp.expand(A(j) * eqs[f'L{i}{j}']), 'AjLji': sp.expand(A(j) * eqs[f'L{j}{i}']),
        'AkLik': sp.expand(A(kk) * eqs[f'L{i}{kk}']), 'AkLki': sp.expand(A(kk) * eqs[f'L{kk}{i}']),
    }
    names = list(cands)
    lam = sp.symbols('l0:%d' % len(names))
    expr = sp.expand(T - sum(l * cands[n] for l, n in zip(lam, names)))
    coeffs = sp.Poly(expr, *ALLVARS_K).coeffs()
    sol = sp.solve(coeffs, lam, dict=True)
    if sol:
        sol0 = {l: sol[0].get(l, l) for l in lam}
        sol0 = {l: v.subs({ll: 0 for ll in lam}) for l, v in sol0.items()}
        combo = {n: sol0[l] for l, n in zip(lam, names) if sol0[l] != 0}
        chk = sp.expand(T - sum(sol0[l] * cands[n] for l, n in zip(lam, names)))
        print(f'(2b) T_{i} =', combo, ' residual:', chk)
        ok &= chk == 0
    else:
        print(f'(2b) T_{i}: no combination found')
        ok = False
print('ALL OK' if ok else 'SOME CHECK FAILED')
