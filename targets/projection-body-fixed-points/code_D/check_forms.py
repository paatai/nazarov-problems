"""Exact checks that the reformulated residuals in sysd.py are equivalent to constructor C's Prop. 2.2 system.

1. With kappa_i := c/(4A_i) - 4H_i:  Kres_i = res_A_i,  Lres_ij = res_L_ij,  Dres_i = res_D_i  (identities).
2. Support evaluation:  Ev_i := c H_i - |Pi K | E_i|  satisfies
      Ev_i = -(res_D_i) - (res_A_i) ... (C's Remark (a), sign conventions of sysd.py)  and
      Ev_i = -Evres_i  (with kappa_i := c/(4A_i) - 4H_i), so Evres_i = 0 is the d-free evaluation.
"""
import sympy as sp
from sysd import (I3, ORDERED, oth, third, w, A, H, nu, a, c, kap, kappa_c, sigma_c, res_A, res_L, res_D,
                  Kres, Lres, Dres, Evres)

sub = {kap[i]: kappa_c(i) for i in I3}
ok = True
for i in I3:
    e1 = sp.simplify(sp.together(Kres(i).subs(sub) - res_A(i)))
    e3 = sp.simplify(sp.together(Dres(i).subs(sub) - res_D(i)))
    print('K', i, e1, ' D', i, e3)
    ok &= (e1 == 0) and (e3 == 0)
for (i, j) in ORDERED:
    e2 = sp.simplify(sp.together(Lres(i, j).subs(sub) - res_L(i, j)))
    print('L', i, j, e2)
    ok &= (e2 == 0)

# support evaluation
for i in I3:
    j, k = oth(i)
    s = sigma_c(i)
    Xij = A(j) + 4 * nu(k, i)          # coefficient of I_j in Pi K | E_i
    Xik = A(k) + 4 * nu(j, i)
    area = s ** 2 * a[i] + 4 * Xij * s * w(i, j) + 4 * Xik * s * w(i, k) + 4 * Xij * Xik
    Ev = c * H(i) - area
    # C's Remark (a) with residuals 'LHS - RHS':  Ev = D + A + 4A_j[(L_ji)-(L_ij)] + 4A_k[(L_ki)-(L_ik)]
    # sysd conventions: res_A = RHS-LHS = -(A as LHS-RHS); res_D = RHS-LHS = -(D as LHS-RHS); res_L = LHS-RHS.
    comb = -res_D(i) - res_A(i) + 4 * A(j) * (res_L(j, i) - res_L(i, j)) + 4 * A(k) * (res_L(k, i) - res_L(i, k))
    e4 = sp.simplify(sp.together(Ev - comb))
    e5 = sp.expand(sp.numer(sp.together(Ev + Evres(i).subs(sub))))
    print('Ev', i, 'Ev - combination =', e4, ';  Ev + Evres =', e5)
    ok &= (e4 == 0) and (e5 == 0)
print('ALL IDENTITIES HOLD' if ok else 'FAILURE')
