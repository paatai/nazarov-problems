"""R5: the finite system of type (P_n) (5n-3 equations, 6n-2 unknowns; parameters s_0, s_i, delta_il = |det(p_i,p_l)|).

Unknowns: c; a0 = |C_0|; b_i = |D_i|; g_i = h_{C_0}(n_i); t_i = h_{D_i}(e_3); r_i = h_{D_i}(p_i); z3 = h_Z(e_3);
          y_i = h_Z(n_i); zeta0 = |Z|E_3 + C_0|; mu_i = |(Z + sum_{l != i} D_l) | span(e_3, n_i)|      (i = 1..n-1)
Checks: (1) for n = 3, p_1 = e_1, p_2 = e_2, s = 1 the system is exactly the system of R2 (variable dictionary below);
        (2) prisms over C_0 + sum s_i I_{p_i} (Z = 0, D_i = 0) solve it for n = 4, 5 with c = 16 s_0 A_0.
"""
import sympy as sp


def pn_system(n, s0, s, delta, V, kappa=None):
    """kappa=None: sigma_0 = c/(4 A_0), sigma_i = c/(4 A_i) (rational form).  kappa=[k0, k1, ...]: kappa as variables,
    sigma = kappa + 4 H, and the definitions E_0 = c - 4 A_0 sigma_0, E_i = c - 4 A_i sigma_i are added to the output."""
    m1 = n - 1
    c, a0, z3, zeta0 = V['c'], V['a0'], V['z3'], V['zeta0']
    b, g, t, r, y, mu = (V[k] for k in ('b', 'g', 't', 'r', 'y', 'mu'))
    R = range(m1)
    A0 = a0 + 4 * sum(s[i] * g[i] for i in R) + 4 * sum(s[i] * s[l] * delta[i][l] for i in R for l in R if i < l)
    A = [b[i] + 4 * s0 * r[i] + 4 * s[i] * t[i] + 4 * s0 * s[i] for i in R]
    H0 = z3 + sum(t) + s0
    H = [y[i] + g[i] + sum(delta[i][l] * (r[l] + s[l]) for l in R if l != i) for i in R]
    hMe3 = [z3 + sum(t[l] for l in R if l != i) for i in R]                  # h_{M_i}(e_3)
    hMn = [y[i] + sum(delta[i][l] * r[l] for l in R if l != i) for i in R]   # h_{M_i}(n_i)
    if kappa is None:
        sig0 = c / (4 * A0); k0 = sig0 - 4 * H0
        sig = [c / (4 * A[i]) for i in R]; k = [sig[i] - 4 * H[i] for i in R]
    else:
        k0, k = kappa[0], list(kappa[1:])
        sig0 = k0 + 4 * H0; sig = [k[i] + 4 * H[i] for i in R]
    d0 = zeta0 - a0
    eq = {}
    eq['A0'] = c * s0 - (16 * s0**2 * zeta0 + 16 * s0 * sum(A[i] * (y[i] + g[i]) for i in R)
                         + 4 * sum(delta[i][l] * A[i] * A[l] for i in R for l in R if i < l))
    for i in R:
        eq[f'A{i+1}'] = c * s[i] - (16 * s[i]**2 * mu[i] + 16 * s[i] * A0 * hMe3[i] + 16 * s[i] * A[i] * hMn[i] + 4 * A0 * A[i])
    for m in R:
        eq[f'L0_{m+1}'] = k0 * g[m] - (mu[m] - sum(delta[i][m] * b[i] for i in R if i != m)
                                       + 4 * t[m] * hMn[m] + 4 * s0 * y[m])
    for i in R:
        eq[f'L{i+1}_e3'] = k[i] * r[i] - (d0 + 4 * sum(r[l] * (y[l] + g[l]) for l in R if l != i)
                                          + 4 * sum(delta[l][mm] * r[l] * r[mm] for l in R for mm in R if l < mm and i not in (l, mm))
                                          + 4 * sum(s[l] * (y[l] + sum(delta[l][mm] * r[mm] for mm in R if mm not in (l, i)))
                                                    for l in R if l != i))
        eq[f'L{i+1}_p'] = k[i] * t[i] - (mu[i] - sum(delta[i][l] * b[l] for l in R if l != i)
                                         + 4 * g[i] * hMe3[i]
                                         + 4 * sum(s[l] * delta[i][l] * (z3 + sum(t[mm] for mm in R if mm not in (l, i)))
                                                   for l in R if l != i))
    eq['D0'] = c * z3 - (sig0**2 * a0 - 16 * s0**2 * zeta0 + 16 * sig0 * sum(s[i] * hMe3[i] * g[i] for i in R)
                         + 64 * sum(delta[i][l] * s[i] * s[l] * hMe3[i] * hMe3[l] for i in R for l in R if i < l))
    for m in R:
        eq[f'D{m+1}'] = c * y[m] - (sig[m]**2 * b[m] + 16 * sig[m] * s0 * (y[m] + g[m]) * r[m]
                                    + 16 * sig[m] * s[m] * hMn[m] * t[m] + 64 * s0 * s[m] * (y[m] + g[m]) * hMn[m]
                                    - 16 * sum(delta[i][m] * s[i]**2 * mu[i] for i in R if i != m))
    if kappa is not None:
        eq['E0'] = c - 4 * A0 * sig0
        for i in R:
            eq[f'E{i+1}'] = c - 4 * A[i] * sig[i]
    return eq, dict(A0=A0, A=A, H0=H0, H=H, sig0=sig0, sig=sig)


def symbols_for(n):
    m1 = n - 1
    V = {k: sp.Symbol(k) for k in ('c', 'a0', 'z3', 'zeta0')}
    for k in ('b', 'g', 't', 'r', 'y', 'mu'):
        V[k] = [sp.Symbol(f'{k}{i+1}') for i in range(m1)]
    return V


if __name__ == '__main__':
    # (1) n = 3 reduction to R2
    from system import cleared_original, eqA, eqL_c, eqD_c, c as C, a, w, z, d
    V = symbols_for(3)
    eq, _ = pn_system(3, 1, [1, 1], [[0, 1], [1, 0]], V)
    # dictionary: C_0 = C_3, D_1 = C_2 (in span(e3,e1) = E_2), D_2 = C_1 (in span(e3,e2) = E_1); n_1 = e_2, n_2 = -e_1
    sub = {V['c']: C, V['a0']: a[3], V['z3']: z[3], V['zeta0']: a[3] + d[3],
           V['b'][0]: a[2], V['b'][1]: a[1], V['g'][0]: w[(3, 2)], V['g'][1]: w[(3, 1)],
           V['t'][0]: w[(2, 3)], V['t'][1]: w[(1, 3)], V['r'][0]: w[(2, 1)], V['r'][1]: w[(1, 2)],
           V['y'][0]: z[2], V['y'][1]: z[1], V['mu'][0]: a[1] + d[1], V['mu'][1]: a[2] + d[2]}
    R2 = {'A1': eqA(1), 'A2': eqA(2), 'A3': eqA(3)}
    for (i, j) in [(1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 2)]:
        R2[f'L{i}{j}'] = eqL_c(i, j)
    for i in (1, 2, 3):
        R2[f'D{i}'] = eqD_c(i)
    match = {'A0': 'A3', 'A1': 'A1', 'A2': 'A2',
             'L0_1': 'L32', 'L0_2': 'L31',          # circle E_3 read at p_1 = e_1 (LHS k_3 w^3_2) and at p_2 = e_2 (k_3 w^3_1)
             'L1_e3': 'L21', 'L1_p': 'L23',         # circle m_1 = E_2 (D_1 = C_2): read at e_3 -> k_2 w^2_1 ; at p_1 = e_1 -> k_2 w^2_3
             'L2_e3': 'L12', 'L2_p': 'L13',         # circle m_2 = E_1 (D_2 = C_1)
             'D0': 'D3', 'D1': 'D2', 'D2': 'D1'}
    ok = True
    for kq, kr in match.items():
        diff = sp.simplify(sp.together(eq[kq].subs(sub) - R2[kr]))
        print(f'(P_3 reduction) {kq} <-> R2 {kr}:', 'identical' if diff == 0 else diff)
        ok &= diff == 0
    print('n=3 reduction:', 'ALL 12 IDENTICAL' if ok else 'MISMATCH')
    # (2) prisms over zonogons-with-a-disc for n = 4, 5 (exact rationals, random parameters)
    import random
    rnd = random.Random(3)
    for n in (4, 5):
        m1 = n - 1
        V = symbols_for(n)
        s0 = sp.Rational(rnd.randint(1, 9), rnd.randint(1, 5))
        s = [sp.Rational(rnd.randint(1, 9), rnd.randint(1, 5)) for _ in range(m1)]
        delta = [[0 if i == l else sp.Rational(rnd.randint(1, 9), 10) for l in range(m1)] for i in range(m1)]
        delta = [[delta[min(i, l)][max(i, l)] for l in range(m1)] for i in range(m1)]
        a0 = sp.Rational(rnd.randint(1, 9), 3); g = [sp.Rational(rnd.randint(1, 9), 4) for _ in range(m1)]
        vals = {V['a0']: a0, V['z3']: 0, V['zeta0']: a0}
        for i in range(m1):
            vals.update({V['b'][i]: 0, V['g'][i]: g[i], V['t'][i]: 0, V['r'][i]: 0, V['y'][i]: 0, V['mu'][i]: 0})
        eq, aux = pn_system(n, s0, s, delta, V)
        A0 = aux['A0'].subs(vals)
        vals[V['c']] = 16 * s0 * A0
        res = {kq: sp.simplify(e.subs(vals)) for kq, e in eq.items()}
        print(f'prism, n={n}: number of equations {len(eq)} (5n-3 = {5*n-3}), unknowns {2*(n-1)*3 + 4 + 0*n} -> 6n-2 = {6*n-2};'
              f' all residuals zero: {all(v == 0 for v in res.values())}')
