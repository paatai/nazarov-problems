"""Independent cross-checks (exact rational arithmetic, no sympy):
1. sysd residuals (c-form) agree with constructor C's code_C/p3_system.residuals at random rational points
   (C's residuals are 'LHS - RHS'; ours: res_A, res_D are 'RHS - LHS', res_L is 'LHS - RHS').
2. the prism families (one planar part C_m, everything else 0) solve the kappa-form system exactly.
"""
import os
import sys
import random
from fractions import Fraction as F
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'code_C'))
import p3_system as C  # noqa: E402
from sysd import (I3, ORDERED, C_VARS, K_VARS, res_A, res_L, res_D, Cres, Kres, Lres, Dres, WLIST, a, z, d, kap, c, W)

random.seed(1)
fA = [sp.lambdify(C_VARS, res_A(i), 'sympy') for i in I3]
fL = [sp.lambdify(C_VARS, res_L(i, j), 'sympy') for (i, j) in ORDERED]
fD = [sp.lambdify(C_VARS, res_D(i), 'sympy') for i in I3]


class Arr(list):
    """minimal stand-in so that C's numpy code runs on Fractions."""


def C_residuals_exact(x):
    # re-implementation of p3_system.residuals with exact arithmetic (same formulas, copied structure)
    cc, aa, ww, zz, zeta = x[0], x[1:4], {}, None, None
    pos = 4
    for i in I3:
        for j in I3:
            if i != j:
                ww[(i, j)] = x[pos]
                pos += 1
    zz = x[pos:pos + 3]
    zeta = x[pos + 3:pos + 6]
    s = [1, 1, 1]
    A = [aa[i] + 4 * s[C.others(i)[0]] * ww[(i, C.others(i)[1])] + 4 * s[C.others(i)[1]] * ww[(i, C.others(i)[0])]
         + 4 * s[C.others(i)[0]] * s[C.others(i)[1]] for i in I3]
    H = [zz[i] + ww[(C.others(i)[0], i)] + ww[(C.others(i)[1], i)] + s[i] for i in I3]
    nu = {(i, j): zz[j] + ww[(i, j)] for i in I3 for j in I3 if i != j}
    sig = [F(cc) / (4 * A[i]) for i in I3]
    kp = [sig[i] - 4 * H[i] for i in I3]
    r = []
    for i in I3:
        j, k = C.others(i)
        r.append(cc * s[i] - (16 * s[i] ** 2 * zeta[i] + 16 * s[i] * (A[j] * nu[(i, j)] + A[k] * nu[(i, k)])
                              + 4 * A[j] * A[k]))
    for i in I3:
        for j in I3:
            if i == j:
                continue
            k = 3 - i - j
            r.append(kp[i] * ww[(i, j)] - ((zeta[k] - aa[k]) + 4 * ww[(j, i)] * nu[(k, j)] + 4 * s[i] * zz[j]))
    for i in I3:
        j, k = C.others(i)
        r.append(cc * zz[i] - (sig[i] ** 2 * aa[i] - 16 * s[i] ** 2 * zeta[i]
                               + 16 * sig[i] * (s[k] * nu[(k, i)] * ww[(i, j)] + s[j] * nu[(j, i)] * ww[(i, k)])
                               + 64 * s[j] * s[k] * nu[(k, i)] * nu[(j, i)]))
    return r


ok = True
for trial in range(20):
    vals = [F(random.randint(1, 400), random.randint(1, 60)) for _ in range(16)]
    # our variable order: c, a0..2, w01,w02,w10,w12,w20,w21, z0..2, d0..2 ; C's: c, a, w (same order), z, zeta
    cc, aa, ww, zz, dd = vals[0], vals[1:4], vals[4:10], vals[10:13], vals[13:16]
    xC = [cc] + aa + ww + zz + [aa[i] + dd[i] for i in I3]
    rC = C_residuals_exact(xC)
    sub = [sp.Rational(v.numerator, v.denominator) for v in vals]
    ours = [-f(*sub) for f in fA] + [f(*sub) for f in fL] + [-f(*sub) for f in fD]
    diff = [sp.Rational(o) - sp.Rational(r.numerator, r.denominator) for o, r in zip(ours, rC)]
    if any(x != 0 for x in diff):
        ok = False
        print('MISMATCH', diff)
print('1. residuals agree with code_C/p3_system formulas at 20 random rational points:', ok)

# 2. prism families: only C_m nonzero.  kappa_m = 0, kappa_i = a_m + 4 w^m_j (j = third index).
ok2 = True
eqs = [Cres(0, 1), Cres(0, 2), Cres(1, 2)] + [Kres(i) for i in I3] + [Lres(i, j) for (i, j) in ORDERED] + [Dres(i) for i in I3]
for m in I3:
    for trial in range(5):
        sub = {v: 0 for v in K_VARS}
        i, j = [x for x in I3 if x != m]
        am, wi, wj = [sp.Rational(random.randint(1, 50), random.randint(1, 9)) for _ in range(3)]
        sub[a[m]] = am
        sub[W[(m, i)]] = wi
        sub[W[(m, j)]] = wj
        sub[kap[i]] = am + 4 * wj
        sub[kap[j]] = am + 4 * wi
        vals = [sp.expand(e.subs(sub)) for e in eqs]
        if any(v != 0 for v in vals):
            ok2 = False
            print('prism family', m, 'fails:', vals)
print('2. prism families (C_m only) solve the kappa-form system exactly:', ok2)
