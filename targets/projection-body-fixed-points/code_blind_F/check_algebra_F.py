"""R1 algebra, exact, for N = 2..NMAX with theta_lm and masses symbolic (flint polynomials):

(i)  second level = first level applied to K' = Pi K:
     first-level readings (valid for every normalized (P_n) body with (H)):
        h_W(e_3) = h3,   h_W(p_l) = S_l - 4 sq (y_l + x_l) - sum_{m!=l} t_lm (A_m + 4 s_m eta_m)
     data of K':  sq' = A0, s_l' = A_l, x_l' = gam_l, y_l' = h_W(p_l), z3' = h_W(e_3), a_l' = 16 s_l^2 zeta_l,
                  w_l' = 4 s_l eta_l, v_l' = del_l, a0' = 16 sq^2 zeta0, d0' = NO - a0', e_l' = NL_l - sum t a_m'
     (NO = |N_0'|, NL_l = |N_l'| new symbols; same theta).  Checks:
        (At0) A0' of K' == 16 sq^2 zeta0 + 16 sq sum A_l (y_l+x_l) + 4 sum t A_l A_m
        (Atl) A_l' of K' == 16 s_l^2 zeta_l + 16 s_l (A0 eta_l + A_l xi_l) + 4 A0 A_l
        (L0)  h_{N_0'}(p_l) := y_l' + x_l' == S_l - sum t (A_m + 4 s_m eta_m)
        (Lp)  h_{N_l'}(e_3) := eta_l' == h3 + 4 sum_{m!=l} s_m xi_m
        (Le)  h_{N_l'}(p_l) := xi_l' == S_l - sum t A_m - 4 sq (y_l + x_l)
        (D0)  h_W(e_3) of K' == NO - 16 sq^2 zeta0 + 16 sum s_m eta_m (y_m'+x_m') + 64 sum t s s eta eta
        (Dl)  h_W(p_l') of K' == NL_l + 4 gam_l eta_l' + 4 del_l xi_l' + 4 gam_l del_l - 16 sum t s_m^2 zeta_m
(ii) kappa identities (kappa-form residuals of polysys.py):
        L0_l = k0 x_l - [e_l + 4 sq y_l + 4 v_l xi_l]
        Le_l = k_l v_l - [e_l + 4 x_l eta_l + 4 sum_{m!=l} t_lm s_m (z3 + sum_{k!=l,m} v_k)]
        Lp_l = k_l w_l - [d0 + 4 sum_{m!=l} w_m (y_m+x_m) + 4 sum_{m<m', m,m'!=l} t w w + 4 sum_{m!=l} s_m (y_m + sum_{k!=m,l} t_mk w_k)]
(iii) every residual is multi-homogeneous for the Z^(2+N) grading of grading.py.
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
import flint
from polysys import var_keys, key_name, System
from grading import check_homogeneous

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8


def first_level(V, N, data):
    """derived quantities and first-level readings for a normalized (P_n) body with given data (dict of polys)."""
    L = range(1, N + 1)
    t = lambda l, m: V['t'][(min(l, m), max(l, m))]
    sq, s = data['sq'], data['s']
    a0, d0, z3 = data['a0'], data['d0'], data['z3']
    x, y, a, w, v, e = data['x'], data['y'], data['a'], data['w'], data['v'], data['e']
    Z = V['zero']
    pairs = [(l, m) for l in L for m in L if l < m]
    D = {}
    D['A0'] = a0 + 4 * sum((s[l] * x[l] for l in L), Z) + 4 * sum((t(l, m) * s[l] * s[m] for l, m in pairs), Z)
    D['A'] = {l: a[l] + 4 * sq * w[l] + 4 * s[l] * v[l] + 4 * sq * s[l] for l in L}
    D['zeta0'] = a0 + d0
    D['zeta'] = {l: sum((t(l, m) * a[m] for m in L if m != l), Z) + e[l] for l in L}
    D['eta'] = {l: z3 + sum((v[m] for m in L if m != l), Z) for l in L}
    D['xi'] = {l: y[l] + sum((t(l, m) * w[m] for m in L if m != l), Z) for l in L}
    alpha = {l: sq + v[l] for l in L}
    beta = {l: x[l] + sum((t(l, m) * s[m] for m in L if m != l), Z) for l in L}
    D['S'] = {l: D['zeta'][l] + 4 * alpha[l] * D['xi'][l] + 4 * beta[l] * D['eta'][l] + 4 * alpha[l] * beta[l] for l in L}
    D['gam'] = {l: 4 * sq * (y[l] + x[l]) for l in L}
    D['del'] = {l: 4 * s[l] * D['xi'][l] for l in L}
    D['h3'] = d0 + 4 * sum((w[m] * (y[m] + x[m]) for m in L), Z) + 4 * sum((t(m, k) * w[m] * w[k] for m, k in pairs), Z)
    D['hWe3'] = D['h3']
    D['hWp'] = {l: D['S'][l] - 4 * sq * (y[l] + x[l]) - sum((t(l, m) * (D['A'][m] + 4 * s[m] * D['eta'][m]) for m in L if m != l), Z)
                for l in L}
    return D


def run(N):
    keys = var_keys(N, masses=True)
    names = [key_name(k) for k in keys] + ['NO'] + ['NL%d' % l for l in range(1, N + 1)]
    ctx = flint.fmpz_mpoly_ctx.get(tuple(names), 'lex')
    gens = ctx.gens()
    G = dict(zip(names, gens))
    L = range(1, N + 1)
    zero = gens[0] - gens[0]
    V = {'t': {(l, m): G['t%d_%d' % (l, m)] for l in L for m in L if l < m}, 'zero': zero}
    t = lambda l, m: V['t'][(min(l, m), max(l, m))]
    data = dict(sq=G['sq'], s={l: G['s%d' % l] for l in L}, a0=G['a0'], d0=G['d0'], z3=G['z3'],
                x={l: G['x%d' % l] for l in L}, y={l: G['y%d' % l] for l in L}, a={l: G['a%d' % l] for l in L},
                w={l: G['w%d' % l] for l in L}, v={l: G['v%d' % l] for l in L}, e={l: G['e%d' % l] for l in L})
    D = first_level(V, N, data)
    NO, NL = G['NO'], {l: G['NL%d' % l] for l in L}
    sq, s = data['sq'], data['s']
    # data of K' = Pi K
    a0p = 16 * sq ** 2 * D['zeta0']
    alp = {l: 16 * s[l] ** 2 * D['zeta'][l] for l in L}
    datap = dict(sq=D['A0'], s=D['A'], a0=a0p, d0=NO - a0p, z3=D['hWe3'],
                 x=D['gam'], y=D['hWp'], a=alp, w={l: 4 * s[l] * D['eta'][l] for l in L}, v=D['del'],
                 e={l: NL[l] - sum((t(l, m) * alp[m] for m in L if m != l), zero) for l in L})
    Dp = first_level(V, N, datap)
    ok = {}
    pairs = [(l, m) for l in L for m in L if l < m]
    ok['At0'] = (Dp['A0'] - (16 * sq ** 2 * D['zeta0'] + 16 * sq * sum((D['A'][l] * (data['y'][l] + data['x'][l]) for l in L), zero)
                             + 4 * sum((t(l, m) * D['A'][l] * D['A'][m] for l, m in pairs), zero))).is_zero()
    ok['Atl'] = all((Dp['A'][l] - (16 * s[l] ** 2 * D['zeta'][l] + 16 * s[l] * (D['A0'] * D['eta'][l] + D['A'][l] * D['xi'][l])
                                   + 4 * D['A0'] * D['A'][l])).is_zero() for l in L)
    ok['L0'] = all(((datap['y'][l] + datap['x'][l]) - (D['S'][l] - sum((t(l, m) * (D['A'][m] + 4 * s[m] * D['eta'][m]) for m in L if m != l), zero))).is_zero() for l in L)
    ok['Lp'] = all((Dp['eta'][l] - (D['h3'] + 4 * sum((s[m] * D['xi'][m] for m in L if m != l), zero))).is_zero() for l in L)
    ok['Le'] = all((Dp['xi'][l] - (D['S'][l] - sum((t(l, m) * D['A'][m] for m in L if m != l), zero) - 4 * sq * (data['y'][l] + data['x'][l]))).is_zero() for l in L)
    ok['D0'] = (Dp['hWe3'] - (NO - 16 * sq ** 2 * D['zeta0'] + 16 * sum((s[m] * D['eta'][m] * (datap['y'][m] + datap['x'][m]) for m in L), zero)
                              + 64 * sum((t(m, k) * s[m] * s[k] * D['eta'][m] * D['eta'][k] for m, k in pairs), zero))).is_zero()
    ok['Dl'] = all((Dp['hWp'][l] - (NL[l] + 4 * D['gam'][l] * Dp['eta'][l] + 4 * D['del'][l] * Dp['xi'][l] + 4 * D['gam'][l] * D['del'][l]
                                    - 16 * sum((t(l, m) * s[m] ** 2 * D['zeta'][m] for m in L if m != l), zero))).is_zero() for l in L)
    # (ii) kappa identities, with polysys residuals (masses symbolic)
    S = System(N, masses=True)
    P = S.residuals()
    Vv = S.v
    xi = S.derived['xi']
    eta = S.derived['eta']
    Zs = S.zero
    okk = True
    for l in L:
        br0 = Vv('e', l) + 4 * Vv('sq') * Vv('y', l) + 4 * Vv('v', l) * xi[l]
        okk &= (P[('L0', l)] - (Vv('k0') * Vv('x', l) - br0)).is_zero()
        bre = Vv('e', l) + 4 * Vv('x', l) * eta[l] + 4 * sum((S.v('t', l, m) * Vv('s', m) * (Vv('z3') + sum((Vv('v', k) for k in L if k not in (l, m)), Zs)) for m in L if m != l), Zs)
        okk &= (P[('Le', l)] - (Vv('k', l) * Vv('v', l) - bre)).is_zero()
        brp = Vv('d0') + 4 * sum((Vv('w', m) * (Vv('y', m) + Vv('x', m)) for m in L if m != l), Zs) \
            + 4 * sum((S.v('t', m, k) * Vv('w', m) * Vv('w', k) for m in L for k in L if m < k and l not in (m, k)), Zs) \
            + 4 * sum((Vv('s', m) * (Vv('y', m) + sum((S.v('t', m, k) * Vv('w', k) for k in L if k not in (m, l)), Zs)) for m in L if m != l), Zs)
        okk &= (P[('Lp', l)] - (Vv('k', l) * Vv('w', l) - brp)).is_zero()
    hom = check_homogeneous(S, P)
    wts = sorted(set((r[0], tuple(sorted(S.res_weight[r]))[0]) for r in P if len(r) == 1 or r[1] == 1))
    return ok, okk, hom, wts


if __name__ == '__main__':
    allok = True
    for N in range(2, NMAX + 1):
        t0 = time.time()
        ok, okk, hom, wts = run(N)
        print('N=%d: second level = first level on Pi K: %s; kappa identities: %s; residuals multi-homogeneous: %s  (%.1f s)' % (
            N, ok, okk, hom, time.time() - t0), flush=True)
        if N == 3:
            print('   residual weights (Lambda, T, rho_1..rho_N) for r in {At0, D0} and index-1 equations:', wts)
        allok &= all(ok.values()) and okk and hom
    print('ALL ALGEBRA CHECKS PASSED' if allok else 'SOME CHECK FAILED')
