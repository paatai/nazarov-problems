"""Closed finite matching system for type (P_n), general n = N + 1 (constructor C §4 notation).

K = Z + C_0 + sum_l D_l + s_q I_{e3} + sum_l s_l I_{p_l},  p_l unit in E_3, D_l in m_l = span(e3, p_l),
theta[l][m] = |p_l x p_m|,  J = J_3 (rotation by 90 degrees in E_3).
Finite data:
  a0 = |C_0|, x_l = h_{C_0}(J p_l), y_l = h_Z(J p_l), z3 = h_Z(e3), zeta0 = |(Z + C_0)|E_3| = a0 + d0,
  a_l = |D_l|, w_l = h_{D_l}(p_l), v_l = h_{D_l}(e3),
  zeta_l = |N_l|, N_l = (Z + sum_{m != l} D_m)|p_l^perp,  zeta_l = sum_{m != l} theta_lm a_m + dl_l  (dl_l > 0).
kappa-form: sigma_0 = k0 + 4 H_0, sigma_l = k_l + 4 H_l with H_0 = h_K(e3), H_l = h_K(J p_l); c = 4 A_0 sigma_0.
Conditions (each residual vanishes on a fixed point Pi^2 K = cK):
  C_l   A_0 sigma_0 = A_l sigma_l
  At_0  |F(Pi K, e3)| = c s_q            At_l  |F(Pi K, p_l)| = c s_l
  L0_l  line part on E_3 read at J p_l   Lp_l, Le_l  line part on m_l read at p_l and at e3
  D_0   diffuse part read at e3          D_l   diffuse part read at J p_l
"""
import sympy as sp


def build(N, theta, s_vals=None):
    """theta: N x N symmetric matrix (sympy Rationals), zero diagonal. s_vals: dict or None (symbols)."""
    k0 = sp.Symbol('k0')
    a0, d0, z3 = sp.symbols('a0 d0 z3')
    k = sp.symbols(f'k1:{N+1}')
    x = sp.symbols(f'x1:{N+1}')
    y = sp.symbols(f'y1:{N+1}')
    a = sp.symbols(f'a1:{N+1}')
    w = sp.symbols(f'w1:{N+1}')
    v = sp.symbols(f'v1:{N+1}')
    dl = sp.symbols(f'dl1:{N+1}')
    if s_vals is None:
        sq = sp.Symbol('sq')
        s = sp.symbols(f's1:{N+1}')
    else:
        sq = s_vals['sq']
        s = s_vals['s']
    L = range(N)
    th = theta
    zeta0 = a0 + d0
    zeta = [sum(th[l][m] * a[m] for m in L if m != l) + dl[l] for l in L]
    eta = [z3 + sum(v[m] for m in L if m != l) for l in L]
    xi = [y[l] + sum(th[l][m] * w[m] for m in L if m != l) for l in L]
    A0 = a0 + 4 * sum(s[l] * x[l] for l in L) + 4 * sum(th[l][m] * s[l] * s[m] for l in L for m in L if l < m)
    A = [a[l] + 4 * sq * w[l] + 4 * s[l] * v[l] + 4 * sq * s[l] for l in L]
    H0 = z3 + sum(v) + sq
    H = [y[l] + x[l] + sum(th[l][m] * (w[m] + s[m]) for m in L) for l in L]
    sig0 = k0 + 4 * H0
    sig = [k[l] + 4 * H[l] for l in L]
    alpha = [sq + v[l] for l in L]
    beta = [x[l] + sum(th[l][m] * s[m] for m in L) for l in L]
    SK = [zeta[l] + 4 * alpha[l] * xi[l] + 4 * beta[l] * eta[l] + 4 * alpha[l] * beta[l] for l in L]
    hWe3 = d0 + 4 * sum(w[m] * (y[m] + x[m]) for m in L) + \
        4 * sum(th[m][n] * w[m] * w[n] for m in L for n in L if m < n)
    R = {}
    for l in L:
        R[f'C{l+1}'] = A0 * sig0 - A[l] * sig[l]
    c0 = 4 * A0 * sig0
    R['At0'] = 16 * sq**2 * zeta0 + 16 * sq * sum(A[l] * (y[l] + x[l]) for l in L) + \
        4 * sum(th[l][m] * A[l] * A[m] for l in L for m in L if l < m) - c0 * sq
    for l in L:
        cl = 4 * A[l] * sig[l]
        R[f'At{l+1}'] = 16 * s[l]**2 * zeta[l] + 16 * s[l] * (A0 * eta[l] + A[l] * xi[l]) + 4 * A0 * A[l] - cl * s[l]
        R[f'L0_{l+1}'] = sig0 * x[l] - (SK[l] - sum(th[l][m] * (A[m] + 4 * s[m] * eta[m]) for m in L))
        R[f'Lp{l+1}'] = sig[l] * w[l] - (hWe3 + 4 * sum(s[m] * xi[m] for m in L if m != l))
        R[f'Le{l+1}'] = sig[l] * v[l] - (SK[l] - sum(th[l][m] * A[m] for m in L) - 4 * sq * (y[l] + x[l]))
    R['D0'] = sig0**2 * a0 + 16 * sig0 * sum(s[m] * eta[m] * x[m] for m in L) + \
        64 * sum(th[m][n] * s[m] * s[n] * eta[m] * eta[n] for m in L for n in L if m < n) - \
        16 * sq**2 * zeta0 - c0 * z3
    for l in L:
        cl = 4 * A[l] * sig[l]
        gam = 4 * sq * (y[l] + x[l])
        del_ = 4 * s[l] * xi[l]
        R[f'D{l+1}'] = sig[l]**2 * a[l] + 4 * sig[l] * (gam * w[l] + del_ * v[l]) + 4 * gam * del_ - \
            16 * sum(s[m]**2 * zeta[m] * th[m][l] for m in L) - cl * y[l]
    R = {key: sp.expand(val) for key, val in R.items()}
    VARS = [k0, *k, a0, d0, *x, *y, z3, *a, *w, *v, *dl]
    if s_vals is None:
        VARS += [sq, *s]
    info = dict(A0=A0, A=A, H0=H0, H=H, k0=k0, k=k, a0=a0, d0=d0, x=x, y=y, z3=z3, a=a, w=w, v=v, dl=dl,
                sq=sq, s=s, sig0=sig0, sig=sig)
    return R, VARS, info
