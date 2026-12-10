"""Closed matching system for type (P_n), n = N + 1 atoms (N atoms p_l on the circle E_3, one atom e_3 off it).

Written from the derivation in constructor_E.md, section 1 (C's Lemma 4.1 applied twice; faces of Pi K at the atom
directions; line parts read at the coordinate directions of their planes; diffuse part read at e_3 and J p_l).

K = Z + C_0 + sum_l D_l + sq I_{e3} + sum_l s_l I_{p_l},  theta[l][m] = |p_l x p_m| (formal positive parameters).
Unknowns (all > 0 on a type-(P_n) body):
  k0, k_l      kappa_0 = sigma_0 - 4 H_0, kappa_l = sigma_l - 4 H_l   (sigma_0 = c/(4 A_0), sigma_l = c/(4 A_l))
  a0, d0       |C_0|,  |(Z + C_0)|E_3| - |C_0|
  x_l, y_l     h_{C_0}(J p_l), h_Z(J p_l)
  z3           h_Z(e_3)
  a_l, w_l, v_l   |D_l|, h_{D_l}(p_l), h_{D_l}(e_3)
  e_l          |(Z + sum_{m != l} D_m)|p_l^perp| - sum_{m != l} theta_lm a_m
Residuals are written "c-side minus the rest"; each vanishes on a solution of Pi^2 K = c K.
"""
import sympy as sp


def symbols(N, masses='symbolic'):
    V = {}
    V['k0'] = sp.Symbol('k0')
    V['k'] = sp.symbols(f'k1:{N+1}')
    V['a0'], V['d0'], V['z3'] = sp.symbols('a0 d0 z3')
    for nm in 'xyawve':
        V[nm] = sp.symbols(f'{nm}1:{N+1}')
    if masses == 'symbolic':
        V['sq'] = sp.Symbol('sq')
        V['s'] = sp.symbols(f's1:{N+1}')
    else:
        V['sq'], V['s'] = masses
    return V


def body_vars(V):
    return [V['k0'], *V['k'], V['a0'], V['d0'], *V['x'], *V['y'], V['z3'], *V['a'], *V['w'], *V['v'], *V['e']]


def build(N, theta, masses='symbolic'):
    V = symbols(N, masses)
    k0, k, a0, d0, z3 = V['k0'], V['k'], V['a0'], V['d0'], V['z3']
    x, y, a, w, v, e, sq, s = V['x'], V['y'], V['a'], V['w'], V['v'], V['e'], V['sq'], V['s']
    T = theta
    L = range(N)
    zeta0 = a0 + d0
    zeta = [sum(T[l][m] * a[m] for m in L if m != l) + e[l] for l in L]
    eta = [z3 + sum(v[m] for m in L if m != l) for l in L]          # h_{N_l}(e_3)
    xi = [y[l] + sum(T[l][m] * w[m] for m in L if m != l) for l in L]  # h_{N_l}(J p_l)
    A0 = a0 + 4 * sum(s[l] * x[l] for l in L) + 4 * sum(T[l][m] * s[l] * s[m] for l in L for m in L if l < m)
    A = [a[l] + 4 * sq * w[l] + 4 * s[l] * v[l] + 4 * sq * s[l] for l in L]
    H0 = z3 + sum(v) + sq
    H = [y[l] + x[l] + sum(T[l][m] * (w[m] + s[m]) for m in L if m != l) for l in L]
    sg0 = k0 + 4 * H0
    sg = [k[l] + 4 * H[l] for l in L]
    c0 = 4 * A0 * sg0
    c = [4 * A[l] * sg[l] for l in L]
    al = [sq + v[l] for l in L]
    be = [x[l] + sum(T[l][m] * s[m] for m in L if m != l) for l in L]
    Sh = [zeta[l] + 4 * al[l] * xi[l] + 4 * be[l] * eta[l] + 4 * al[l] * be[l] for l in L]   # |K|p_l^perp|
    hW3 = d0 + 4 * sum(w[m] * (y[m] + x[m]) for m in L) + 4 * sum(T[m][n] * w[m] * w[n] for m in L for n in L if m < n)
    R = {}
    for l in L:
        R[f'C{l+1}'] = A0 * sg0 - A[l] * sg[l]
    R['At0'] = c0 * sq - (16 * sq**2 * zeta0 + 16 * sq * sum(A[l] * (y[l] + x[l]) for l in L)
                          + 4 * sum(T[l][m] * A[l] * A[m] for l in L for m in L if l < m))
    for l in L:
        R[f'At{l+1}'] = c[l] * s[l] - (16 * s[l]**2 * zeta[l] + 16 * s[l] * (A0 * eta[l] + A[l] * xi[l]) + 4 * A0 * A[l])
    for l in L:
        R[f'L0_{l+1}'] = sg0 * x[l] - (Sh[l] - sum(T[l][m] * (A[m] + 4 * s[m] * eta[m]) for m in L if m != l))
    for l in L:
        R[f'Lp{l+1}'] = sg[l] * w[l] - (hW3 + 4 * sum(s[m] * xi[m] for m in L if m != l))
    for l in L:
        R[f'Le{l+1}'] = sg[l] * v[l] - (Sh[l] - sum(T[l][m] * A[m] for m in L if m != l) - 4 * sq * (y[l] + x[l]))
    R['D0'] = c0 * z3 - (sg0**2 * a0 + 16 * sg0 * sum(s[m] * eta[m] * x[m] for m in L)
                         + 64 * sum(T[m][n] * s[m] * s[n] * eta[m] * eta[n] for m in L for n in L if m < n)
                         - 16 * sq**2 * zeta0)
    for l in L:
        gam = 4 * sq * (y[l] + x[l])
        dlt = 4 * s[l] * xi[l]
        R[f'D{l+1}'] = c[l] * y[l] - (sg[l]**2 * a[l] + 4 * sg[l] * (gam * w[l] + dlt * v[l]) + 4 * gam * dlt
                                      - 16 * sum(T[m][l] * s[m]**2 * zeta[m] for m in L if m != l))
    R = {key: sp.expand(val) for key, val in R.items()}
    info = dict(V=V, A0=A0, A=A, H0=H0, H=H, sg0=sg0, sg=sg, c0=c0, c=c, zeta0=zeta0, zeta=zeta,
                eta=eta, xi=xi, Sh=Sh, hW3=hW3)
    return R, info


def theta_ones(N):
    return [[0 if l == m else sp.Integer(1) for m in range(N)] for l in range(N)]
