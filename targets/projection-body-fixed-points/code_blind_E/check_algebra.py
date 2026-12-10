"""Two exact checks of the algebra behind R2/R3.

(1) Second level = first level applied to K' = Pi K.  The first-level formulas (exact on discrete bodies, numerics_R1R2.py)
      h_W(e3)  = d0 + 4 sum_m w_m (y_m + x_m) + 4 sum_{m<m'} th w_m w_m'                                       (F_e)
      h_W(p_l) = S_l - sum_{m!=l} th_lm (A_m + 4 s_m eta_m) - 4 sq (y_l + x_l)                                  (F_p)
    applied to K' with data  sq' = A0, s'_m = A_m, p'_m = J p_m,  a0' = 16 sq^2 zeta0, x'_m = 4 sq (y_m + x_m), y'_m = h_W(p_m),
    z3' = h_W(e3), a'_m = 16 s_m^2 zeta_m, w'_m = 4 s_m eta_m, v'_m = 4 s_m xi_m, d0' = |N0'| - a0', zeta'_l = |N_l'|,
    must give the pre-matching forms used for (D_0) and (D_l):
      h_W''(e3)   = |N0'| + 16 sum s_m eta_m h_{N0'}(p_m) + 64 sum th s s eta eta - 16 sq^2 zeta0,  h_{N0'}(p_m) = y'_m + x'_m
      h_W''(Jp_l) = |N_l'| + 4 gam_l h_{N_l'}(e3) + 4 dlt_l h_{N_l'}(p_l) + 4 gam_l dlt_l - 16 sum_{m!=l} th s_m^2 zeta_m,
         h_{N_l'}(e3) = h_W(e3) + sum_{m!=l} 4 s_m xi_m,  h_{N_l'}(p_l) = h_W(p_l) + sum_{m!=l} 4 th s_m eta_m.
    Checked symbolically with general theta, for N = 3 and N = 4 lines.
(2) The prisms K = (C_0 + sum s_l I_{p_l}) x s_q I_{e3} solve Pi^2 K = 16 s_q |C| K.  In the variables of R2 they are the
    boundary points Z = 0, D_l = 0 (y = z3 = d0 = a = w = v = e = 0), kappa_0 = 0, kappa_l = A0/s_l - 4 H_l >= 0.  Every P_r
    (my kappa form) must vanish there, hence also Q = sum lambda_r P_r of the certificate; checked exactly at random rational
    points (theta == 1 normal form for P4).
"""
import random
from fractions import Fraction
import sympy as sp
from system_E import make_vars, kappa_system, derived, th


def check_second_level(N):
    L = range(1, N + 1)
    t = {(l, m): sp.Symbol(f't{l}{m}', positive=True) for l in L for m in L if l < m}
    names, V = make_vars(N, with_masses=True)
    masses = {'sq': V['sq'], **{l: V[f's{l}'] for l in L}}
    D = derived(N, V, t, masses, sigma={'0': 0, **{l: 0 for l in L}})
    sq, s, x, y = D['sq'], D['s'], D['x'], D['y']
    A0, A, eta, xi, zeta, zeta0 = D['A0'], D['A'], D['eta'], D['xi'], D['zeta'], D['zeta0']
    hWe, N0p = sp.Symbol('hWe3'), sp.Symbol('N0p')
    hWp = {l: sp.Symbol(f'hWp{l}') for l in L}
    Nlp = {l: sp.Symbol(f'Nlp{l}') for l in L}
    # data of K'
    sqp, sp_ = A0, A
    a0p = 16 * sq**2 * zeta0
    xp = {m: 4 * sq * (y[m] + x[m]) for m in L}
    yp = {m: hWp[m] for m in L}
    z3p = hWe
    ap = {m: 16 * s[m]**2 * zeta[m] for m in L}
    wp = {m: 4 * s[m] * eta[m] for m in L}
    vp = {m: 4 * s[m] * xi[m] for m in L}
    d0p = N0p - a0p
    # (F_e) for K'
    Fe = d0p + 4 * sum(wp[m] * (yp[m] + xp[m]) for m in L) \
        + 4 * sum(th(t, m, k) * wp[m] * wp[k] for m in L for k in L if m < k)
    pre0 = N0p + 16 * sum(s[m] * eta[m] * (yp[m] + xp[m]) for m in L) \
        + 64 * sum(th(t, m, k) * s[m] * s[k] * eta[m] * eta[k] for m in L for k in L if m < k) - 16 * sq**2 * zeta0
    ok = sp.expand(Fe - pre0) == 0
    # (F_p) for K' at line l
    Ap = {m: ap[m] + 4 * sqp * wp[m] + 4 * sp_[m] * vp[m] + 4 * sqp * sp_[m] for m in L}
    etap = {m: z3p + sum(vp[k] for k in L if k != m) for m in L}
    for l in L:
        xil = yp[l] + sum(th(t, l, m) * wp[m] for m in L if m != l)
        alpha = sqp + vp[l]
        beta = xp[l] + sum(th(t, l, m) * sp_[m] for m in L if m != l)
        Sl = Nlp[l] + 4 * alpha * xil + 4 * beta * etap[l] + 4 * alpha * beta
        Fp = Sl - sum(th(t, l, m) * (Ap[m] + 4 * sp_[m] * etap[m]) for m in L if m != l) - 4 * sqp * (yp[l] + xp[l])
        gam, dlt = 4 * sq * (y[l] + x[l]), 4 * s[l] * xi[l]
        hNe = hWe + sum(4 * s[m] * xi[m] for m in L if m != l)
        hNp = hWp[l] + sum(4 * th(t, l, m) * s[m] * eta[m] for m in L if m != l)
        prel = Nlp[l] + 4 * gam * hNe + 4 * dlt * hNp + 4 * gam * dlt \
            - 16 * sum(th(t, l, m) * s[m]**2 * zeta[m] for m in L if m != l)
        ok &= sp.expand(Fp - prel) == 0
    return ok


def check_prisms(trials=5):
    import json
    from verify_cert import main as verify
    ok_all = True
    _, Q, Pd, cert = verify('P4')
    names = cert['variables']
    for _ in range(trials):
        val = {n: Fraction(0) for n in names}
        val['sq'] = Fraction(random.randint(1, 9), random.randint(1, 9))
        for l in (1, 2, 3):
            val[f's{l}'] = Fraction(random.randint(1, 9), random.randint(1, 9))
            val[f'x{l}'] = Fraction(random.randint(1, 9), random.randint(1, 9))
        val['a0'] = Fraction(random.randint(1, 9), random.randint(1, 9))
        A0 = val['a0'] + 4 * sum(val[f's{l}'] * val[f'x{l}'] for l in (1, 2, 3)) \
            + 4 * sum(val[f's{l}'] * val[f's{m}'] for l in (1, 2, 3) for m in (1, 2, 3) if l < m)
        for l in (1, 2, 3):
            Hl = val[f'x{l}'] + sum(val[f's{m}'] for m in (1, 2, 3) if m != l)
            val[f'k{l}'] = A0 / val[f's{l}'] - 4 * Hl
            assert val[f'k{l}'] >= 0
        pt = [val[n] for n in names]

        def ev(poly):
            tot = Fraction(0)
            for mon, co in poly.items():
                term = Fraction(co)
                for e, v in zip(mon, pt):
                    if e:
                        term *= v ** e
                tot += term
            return tot
        res = {r: ev(Pd[r]) for r in Pd}
        qv = ev(Q)
        ok = all(v == 0 for v in res.values()) and qv == 0
        ok_all &= ok
        print('prism point: all P_r = 0:', all(v == 0 for v in res.values()), '; Q = ', qv)
    return ok_all


def check_kappa_identities(N):
    """(3) The line equations in kappa form are  kappa * variable = explicit polynomial with positive coefficients:
       P_{L0_l} = k0 x_l - [e_l + 4 sq y_l + 4 v_l xi_l]
       P_{Le_l} = k_l v_l - [e_l + 4 x_l eta_l + 4 sum_{m!=l} th_lm s_m (z3 + sum_{k!=l,m} v_k)]
       P_{Lp_l} = k_l w_l - [d0 + 4 sum_{m!=l} w_m (y_m + x_m) + 4 sum_{m<m', m,m'!=l} th w_m w_m'
                              + 4 sum_{m!=l} s_m (y_m + sum_{k!=m,l} th_mk w_k)]   (general theta)."""
    L = range(1, N + 1)
    t = {(l, m): sp.Symbol(f't{l}{m}', positive=True) for l in L for m in L if l < m}
    names, V = make_vars(N, with_masses=True)
    masses = {'sq': V['sq'], **{l: V[f's{l}'] for l in L}}
    P = kappa_system(N, V, t, masses)
    D = derived(N, V, t, masses)
    sq, s, x, y, w, v, e, z3, d0 = D['sq'], D['s'], D['x'], D['y'], D['w'], D['v'], D['e'], D['z3'], D['d0']
    ok = True
    for l in L:
        k0, kl = V['k0'], V[f'k{l}']
        ok &= sp.expand(P[f'L0_{l}'] - (k0 * x[l] - (e[l] + 4 * sq * y[l] + 4 * v[l] * D['xi'][l]))) == 0
        ok &= sp.expand(P[f'Le{l}'] - (kl * v[l] - (e[l] + 4 * x[l] * D['eta'][l] + 4 * sum(
            th(t, l, m) * s[m] * (z3 + sum(v[k] for k in L if k not in (l, m))) for m in L if m != l)))) == 0
        ok &= sp.expand(P[f'Lp{l}'] - (kl * w[l] - (d0 + 4 * sum(w[m] * (y[m] + x[m]) for m in L if m != l)
                        + 4 * sum(th(t, m, mm) * w[m] * w[mm] for m in L for mm in L if m < mm and l not in (m, mm))
                        + 4 * sum(s[m] * (y[m] + sum(th(t, m, k) * w[k] for k in L if k not in (m, l))) for m in L if m != l)))) == 0
    return ok


if __name__ == '__main__':
    random.seed(5)
    for N in (3, 4):
        print(f'N = {N}: second level = first level applied to Pi K (general theta):', check_second_level(N))
        print(f'N = {N}: kappa identities for (L0), (Le), (Lp) (general theta):', check_kappa_identities(N))
    print('prism family check:', check_prisms())
