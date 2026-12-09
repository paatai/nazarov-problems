"""Paper audit 1 (version 3): independent interval enclosure of xi_1, xi_2, xi_3 (Lemma 5.8 of main.tex).

The expressions are the paper's (re-derived from scratch in audit_symbolic.py).  Differences from code/constants_c4.py:
the alpha-range I_alpha (widened by 1e-12) is cut into N_A = 1500 cells and the P-range into N_P = 4 cells; sympy
generates the coefficients and the partial derivatives; evaluation is in mpmath iv (outward rounding), 30 digits.
"""
import sys
import sympy as sp
from mpmath import iv, mpf

iv.dps = 30
N_A, N_P = 1500, 4

P, P1, P2, U, V, al = sp.symbols('P P1 P2 U V alpha')
S, C = sp.sin(al), sp.cos(al)
br_tt = (-3 * S ** 2 * P1 ** 2 * U ** 2 - 6 * P * S ** 3 * P1 ** 2 * U - 3 * P ** 2 * S ** 4 * P1 ** 2
         - 10 * P * C * S * P1 * U ** 2 - 12 * P ** 2 * C * S ** 2 * P1 * U + P ** 2 * S ** 3 * P1 * V
         - 3 * P ** 3 * C * S ** 3 * P1 + P * S ** 2 * P2 * U ** 2 + 2 * P ** 2 * S ** 3 * P2 * U + P ** 3 * S ** 4 * P2
         - 3 * P ** 2 * (5 * C ** 2 + S ** 2) * U ** 2 + 3 * P ** 3 * C * S ** 2 * V)
br_t = P1 * P * S ** 2 + P1 * U * S + 3 * C * U * P   # times 1/(P^3 S^5)
Gexpr = (P * S ** 2 * P2 - 3 * S ** 2 * P1 ** 2 - 10 * P * C * S * P1 - 3 * P ** 2 * (S ** 2 + 5 * C ** 2)) / (P ** 5 * S ** 7)

mods = [{'sin': iv.sin, 'cos': iv.cos}, 'mpmath']


def monomials(bracket, den, vars_):
    poly = sp.Poly(sp.expand(bracket), *vars_)
    out = []
    for mon, coef in poly.terms():
        deg = sum(mon)
        assert deg >= 1
        out.append((mon, deg, sp.lambdify((P, al), coef / den, modules=mods)))
    return out


mon_t = monomials(br_t, P ** 3 * S ** 5, (P1, U))
mon_tt = monomials(br_tt, P ** 5 * S ** 7, (P1, P2, U, V))
dG = [sp.lambdify((P, P1, P2, al), sp.diff(Gexpr, v), modules=mods) for v in (P, P1, P2, al)]


def absmax(x):
    return max(abs(mpf(x.a)), abs(mpf(x.b)))


def run(lam0):
    eta0i = iv.mpf('0.01')                 # an interval containing 1/100
    eta0 = mpf(eta0i.b)                    # its upper endpoint, used where a larger eta0 is safe
    hp = 1 + eta0i
    u0 = iv.mpf(str(lam0)) * hp
    Cp = u0 + eta0i
    Sm = iv.sqrt(1 - Cp ** 2)
    from mpmath import mp
    with mp.workdps(50):
        A0 = mp.acos(mpf(Cp.b)) - mpf('1e-12')     # Cp.b is the largest C_+, so its arccos is the smallest
        A1 = mp.pi - mp.acos(mpf(Cp.b)) + mpf('1e-12')
    Plo, Phi = mpf((1 - eta0i).a) - mpf('1e-25'), mpf((1 + eta0i).b) + mpf('1e-25')
    Pcells = [iv.mpf([Plo + (Phi - Plo) * i / N_P, Plo + (Phi - Plo) * (i + 1) / N_P]) for i in range(N_P)]
    Pcells[0] = iv.mpf([Plo, Pcells[0].b]); Pcells[-1] = iv.mpf([Pcells[-1].a, Phi])
    E = iv.mpf([-eta0, eta0])
    sup_t = [mpf(0)] * len(mon_t)
    sup_tt = [mpf(0)] * len(mon_tt)
    sup_G = [mpf(0)] * 4
    for k in range(N_A):
        ak = iv.mpf([A0 + (A1 - A0) * k / N_A, A0 + (A1 - A0) * (k + 1) / N_A])
        for Pc in Pcells:
            for i, (_, _, fn) in enumerate(mon_t):
                sup_t[i] = max(sup_t[i], absmax(fn(Pc, ak)))
            for i, (_, _, fn) in enumerate(mon_tt):
                sup_tt[i] = max(sup_tt[i], absmax(fn(Pc, ak)))
            for i in range(4):
                sup_G[i] = max(sup_G[i], absmax(dG[i](Pc, E, E, ak)))
    xi1 = sum(eta0 ** (d - 1) * s for (_, d, _), s in zip(mon_t, sup_t))
    xi2 = sum(eta0 ** (d - 1) * s for (_, d, _), s in zip(mon_tt, sup_tt))
    xi3 = sup_G[0] + sup_G[1] + sup_G[2] + sup_G[3] / mpf(Sm.a)
    rm = 1 - eta0i
    xi1_closed = 1 / (rm ** 2 * Sm ** 3) + eta0i / (rm ** 3 * Sm ** 4) + 3 * Cp / (rm ** 2 * Sm ** 5)
    print("lambda_0 = %s: %d monomials in d_theta Xi, %d in d_theta^2 Xi" % (lam0, len(mon_t), len(mon_tt)))
    print("   xi_1 <= %.6f (cells), closed form <= %.6f" % (xi1, mpf(xi1_closed.b)))
    print("   xi_2 <= %.6f" % xi2)
    print("   xi_3 parts: |G_P| <= %.4f |G_P1| <= %.4f |G_P2| <= %.4f |G_alpha| <= %.4f ; S_- >= %.6f ; xi_3 <= %.4f"
          % (sup_G[0], sup_G[1], sup_G[2], sup_G[3], mpf(Sm.a), xi3))
    return float(xi1), float(mpf(xi1_closed.b)), float(xi2), float(xi3), [float(s) for s in sup_G]


table = {0.4: (3.3954, 5.5007, 100.87, (33.29, 7.83, 1.67, 52.87)), 0.5: (5.0453, 8.3880, 214.65, None)}
for lam0 in (0.4, 0.5):
    x1, x1c, x2, x3, parts = run(lam0)
    t1, t2, t3, tp = table[lam0]
    ok = x1c <= t1 and x2 <= t2 and x3 <= t3
    if tp:
        ok = ok and all(p <= q for p, q in zip(parts, tp))
    print("   below the table values (%s, %s, %s%s): %s" % (t1, t2, t3, ", parts " + str(tp) if tp else "", ok))
