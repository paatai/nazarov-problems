"""Exact checks of the general-n closed system (pn_system.py).

(1) n = 3: under p_1 = e_1, p_2 = e_2 (J e_1 = e_2, J e_2 = -e_1) and kappa := c/(4A) - 4H, every residual of
    pn_system equals constructor C's residual (code_D/sysd.py: res_A, res_L, res_D), and the C_l vanish.
(2) n = 4, p_3 = (3/5, 4/5): every prism over C_0 + sum_l s_l I_{p_l} (Z = D_l = 0) solves the system identically
    in a0, x_l, s (c = 16 s_q A_0).
(3) n = 4: in each line condition the coefficient structure kappa * (variable) = P with P having nonnegative
    coefficients (so kappa > 0 on positive solutions), with s symbolic.
"""
import sympy as sp
import sysd
from pn_system import build

R1 = sp.Integer(1)


def check_n3():
    th = [[0, R1], [R1, 0]]
    R, VARS, I = build(2, th, s_vals={'sq': R1, 's': (R1, R1)})
    W = sysd.W
    sub = {I['a0']: sysd.a[2], I['d0']: sysd.d[2], I['x'][0]: W[(2, 1)], I['x'][1]: W[(2, 0)],
           I['z3']: sysd.z[2], I['y'][0]: sysd.z[1], I['y'][1]: sysd.z[0],
           I['a'][0]: sysd.a[1], I['w'][0]: W[(1, 0)], I['v'][0]: W[(1, 2)],
           I['a'][1]: sysd.a[0], I['w'][1]: W[(0, 1)], I['v'][1]: W[(0, 2)],
           I['dl'][0]: sysd.d[0], I['dl'][1]: sysd.d[1],
           I['k0']: sysd.kappa_c(2), I['k'][0]: sysd.kappa_c(1), I['k'][1]: sysd.kappa_c(0)}
    target = {'C1': 0, 'C2': 0,
              'At0': sysd.res_A(2), 'At1': sysd.res_A(0), 'At2': sysd.res_A(1),
              'L0_1': sysd.res_L(2, 1), 'L0_2': sysd.res_L(2, 0),
              'Lp1': sysd.res_L(1, 0), 'Le1': sysd.res_L(1, 2), 'Lp2': sysd.res_L(0, 1), 'Le2': sysd.res_L(0, 2),
              'D0': sysd.res_D(2), 'D1': sysd.res_D(1), 'D2': sysd.res_D(0)}
    ok = True
    for key, val in R.items():
        diff = sp.simplify(sp.together(val.subs(sub, simultaneous=True) - target[key]))
        good = diff == 0
        ok &= good
        print(f"  n=3 {key:5s} == C's residual: {good}")
    return ok


def theta4():
    p = [(R1, 0), (0, R1), (sp.Rational(3, 5), sp.Rational(4, 5))]
    return [[abs(p[l][0] * p[m][1] - p[l][1] * p[m][0]) for m in range(3)] for l in range(3)]


def check_prism_n4():
    th = theta4()
    R, VARS, I = build(3, th)
    sq, s = I['sq'], I['s']
    A0 = I['A0']
    zero = {I['d0']: 0, I['z3']: 0}
    for l in range(3):
        zero.update({I['y'][l]: 0, I['a'][l]: 0, I['w'][l]: 0, I['v'][l]: 0, I['dl'][l]: 0})
    c = 16 * sq * A0
    A0z = A0.subs(zero)
    sub = dict(zero)
    sub[I['k0']] = sp.together(c.subs(zero) / (4 * A0z) - 4 * I['H0'].subs(zero))
    for l in range(3):
        Al = I['A'][l].subs(zero)
        sub[I['k'][l]] = sp.together(c.subs(zero) / (4 * Al) - 4 * I['H'][l].subs(zero))
    ok = True
    for key, val in R.items():
        r = sp.simplify(sp.together(val.subs(sub, simultaneous=True)))
        ok &= (r == 0)
    print("  n=4 prism family over C_0 + zonogon solves all", len(R), "equations identically:", ok)
    return ok


def check_kappa_sign_n4():
    th = theta4()
    R, VARS, I = build(3, th)
    ok = True
    for key in R:
        if not key.startswith('L'):
            continue
        l = int(key[-1]) - 1
        if key.startswith('L0'):
            kv, var = I['k0'], I['x'][l]
        elif key.startswith('Lp'):
            kv, var = I['k'][l], I['w'][l]
        else:
            kv, var = I['k'][l], I['v'][l]
        P = sp.expand(kv * var - R[key])
        poly = sp.Poly(P, *VARS)
        neg = [m for m, cf in poly.terms() if cf < 0]
        has_d = any(P.coeff(dd) != 0 for dd in [I['d0'], *I['dl']])
        good = (not neg) and kv not in P.free_symbols and has_d
        ok &= good
        print(f"  n=4 {key:5s}: kappa*var = P, P has {len(poly.terms())} terms, negative: {len(neg)}, contains a d: {has_d}")
    return ok


if __name__ == "__main__":
    a = check_n3()
    b = check_prism_n4()
    c = check_kappa_sign_n4()
    print("ALL PASS" if (a and b and c) else "SOME CHECK FAILED")
