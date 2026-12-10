"""Hostile auditor E: the blind CD reconstruction's (P_n) system (blind_reconstruction_CD.md §5.4, transcribed by hand in its own
notation) versus the auditor's residuals (hv_cert.geometry), under the dictionary
  s0 -> s_q, s_i -> s_l, delta_il -> theta_lm, n_i = e3 x p_i -> J p_l,
  a0 -> a0, z3 -> z3, zeta0 -> a0 + d0, b_i -> a_l, g_i -> x_l, t_i -> v_l, r_i -> w_l, y_i -> y_l,
  mu_i = |M_i| -> zeta_l = sum_{m != l} theta_lm a_m + e_l,  h_{M_i}(e3) -> eta_l,  h_{M_i}(n_i) -> xi_l,
  c -> 4 A0 sigma0 in (A_0), (D_0) and 4 A_i sigma_i in (A_i), (D_i);  sigma = kappa + 4H.
Blind CD's line equations are already in kappa-form (kappa * unknown = right side).
"""
import sympy as sp
from hv_cert import geometry


class RingSym:
    def var(self, name):
        return sp.Symbol(name)


def check(N, theta):
    G = geometry(RingSym(), N, theta)
    S = sp.Symbol
    L = range(N)
    s0, a0, z3 = S('sq'), S('a0'), S('z3')
    zeta0 = a0 + S('d0')
    s = [S(f's{i+1}') for i in L]
    b = [S(f'a{i+1}') for i in L]
    g = [S(f'x{i+1}') for i in L]
    t = [S(f'v{i+1}') for i in L]
    r = [S(f'w{i+1}') for i in L]
    y = [S(f'y{i+1}') for i in L]
    k0, k = S('k0'), [S(f'k{i+1}') for i in L]
    d = theta
    mu = [sum(d[i][l] * b[l] for l in L if l != i) + S(f'e{i+1}') for i in L]
    hMe = [z3 + sum(t[l] for l in L if l != i) for i in L]
    hMn = [y[i] + sum(d[i][l] * r[l] for l in L if l != i) for i in L]
    A0 = a0 + 4 * sum(s[i] * g[i] for i in L) + 4 * sum(s[i] * s[l] * d[i][l] for i in L for l in L if i < l)
    A = [b[i] + 4 * s0 * r[i] + 4 * s[i] * t[i] + 4 * s0 * s[i] for i in L]
    H0 = z3 + sum(t) + s0
    H = [y[i] + g[i] + sum(d[i][l] * (r[l] + s[l]) for l in L if l != i) for i in L]
    sig0, sig = k0 + 4 * H0, [k[i] + 4 * H[i] for i in L]
    c0, c = 4 * A0 * sig0, [4 * A[i] * sig[i] for i in L]
    blind = {}
    blind['At0'] = c0 * s0 - (16 * s0**2 * zeta0 + 16 * s0 * sum(A[i] * (y[i] + g[i]) for i in L)
                              + 4 * sum(d[i][l] * A[i] * A[l] for i in L for l in L if i < l))
    for i in L:
        blind[f'At{i+1}'] = c[i] * s[i] - (16 * s[i]**2 * mu[i] + 16 * s[i] * A0 * hMe[i] + 16 * s[i] * A[i] * hMn[i] + 4 * A0 * A[i])
        blind[f'L0_{i+1}'] = k0 * g[i] - (mu[i] - sum(d[j][i] * b[j] for j in L if j != i) + 4 * t[i] * hMn[i] + 4 * s0 * y[i])
        blind[f'Lp{i+1}'] = k[i] * r[i] - (S('d0') + 4 * sum(r[l] * (y[l] + g[l]) for l in L if l != i)
                                           + 4 * sum(d[l][m] * r[l] * r[m] for l in L for m in L if l < m and i not in (l, m))
                                           + 4 * sum(s[l] * (y[l] + sum(d[l][m] * r[m] for m in L if m not in (l, i))) for l in L if l != i))
        blind[f'Le{i+1}'] = k[i] * t[i] - (mu[i] - sum(d[i][l] * b[l] for l in L if l != i) + 4 * g[i] * hMe[i]
                                           + 4 * sum(s[l] * d[i][l] * (z3 + sum(t[m] for m in L if m not in (l, i))) for l in L if l != i))
        blind[f'C{i+1}'] = A0 * sig0 - A[i] * sig[i]
    blind['D0'] = c0 * z3 - (sig0**2 * a0 - 16 * s0**2 * zeta0 + 16 * sig0 * sum(s[i] * hMe[i] * g[i] for i in L)
                             + 64 * sum(d[i][l] * s[i] * s[l] * hMe[i] * hMe[l] for i in L for l in L if i < l))
    for m in L:
        blind[f'D{m+1}'] = c[m] * y[m] - (sig[m]**2 * b[m] + 16 * sig[m] * s0 * (y[m] + g[m]) * r[m] + 16 * sig[m] * s[m] * hMn[m] * t[m]
                                          + 64 * s0 * s[m] * (y[m] + g[m]) * hMn[m] - 16 * sum(d[i][m] * s[i]**2 * mu[i] for i in L if i != m))
    res = {}
    for key, val in G['P'].items():
        diff = sp.expand(val - blind[key])
        summ = sp.expand(val + blind[key])
        res[key] = '+' if diff == 0 else ('-' if summ == 0 else 'DIFF')
    return res


t12, t13, t23 = sp.symbols('t12 t13 t23', positive=True)
ok = True
for label, N, th in [('N=3, theta==1', 3, [[1] * 3 for _ in range(3)]),
                     ('N=3, symbolic theta', 3, [[0, t12, t13], [t12, 0, t23], [t13, t23, 0]]),
                     ('N=4, Theta(u=1)', 4, [[0, 3, 5, 4], [3, 0, 4, 5], [5, 4, 0, 3], [4, 5, 3, 0]])]:
    res = check(N, th)
    good = all(v != 'DIFF' for v in res.values())
    ok &= good
    print(f'{label}: blind CD R5 system == auditor residuals (up to sign) for all {len(res)} equations: {good}; signs: '
          + ' '.join(f'{k}{v}' for k, v in sorted(res.items())))
print('BLIND CD R5 == E SYSTEM' if ok else 'DIFFERENCES')
