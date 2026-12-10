"""The (P_n) matching system (n = N+1 atoms: e_3 and N lines p_1..p_N in E_3), rebuilt from my own derivation.

Two forms:
  * rational form (c an unknown, sigma_0 = c/(4A_0), sigma_l = c/(4A_l)) -- used for numerics against geometry;
  * kappa form: sigma_0 := k0 + 4 H_0, sigma_l := kl + 4 H_l, c := 4 A_0 sigma_0 in (At_0),(D_0) and c := 4 A_l sigma_l in
    (At_l),(D_l), plus C_l := A_0 sigma_0 - A_l sigma_l.  Every polynomial is written "left side minus right side" of R2.

theta: dict {(l,m): value} for l<m (numbers or symbolic expressions); masses: dict {'sq': ..., 1: ..., ...} (numbers or symbols).
"""
import sympy as sp


def make_vars(N, with_masses=True):
    names = ['k0'] + [f'k{l}' for l in range(1, N + 1)] + ['a0', 'd0'] + [f'x{l}' for l in range(1, N + 1)] \
        + [f'y{l}' for l in range(1, N + 1)] + ['z3'] + [f'a{l}' for l in range(1, N + 1)] + [f'w{l}' for l in range(1, N + 1)] \
        + [f'v{l}' for l in range(1, N + 1)] + [f'e{l}' for l in range(1, N + 1)]
    if with_masses:
        names += ['sq'] + [f's{l}' for l in range(1, N + 1)]
    syms = sp.symbols(' '.join(names), positive=True)
    return names, dict(zip(names, syms))


def th(theta, l, m):
    if l == m:
        return 0
    return theta[(min(l, m), max(l, m))]


def derived(N, V, theta, masses, sigma=None):
    """All derived quantities of the statement.  sigma: None -> kappa form; else dict with sigma_0, sigma_l."""
    L = range(1, N + 1)
    sq = masses['sq']
    s = {l: masses[l] for l in L}
    a0, d0, z3 = V['a0'], V['d0'], V['z3']
    x = {l: V[f'x{l}'] for l in L}; y = {l: V[f'y{l}'] for l in L}
    a = {l: V[f'a{l}'] for l in L}; w = {l: V[f'w{l}'] for l in L}
    v = {l: V[f'v{l}'] for l in L}; e = {l: V[f'e{l}'] for l in L}
    A0 = a0 + 4 * sum(s[l] * x[l] for l in L) + 4 * sum(th(theta, l, m) * s[l] * s[m] for l in L for m in L if l < m)
    A = {l: a[l] + 4 * sq * w[l] + 4 * s[l] * v[l] + 4 * sq * s[l] for l in L}
    H0 = z3 + sum(v[l] for l in L) + sq
    H = {l: y[l] + x[l] + sum(th(theta, l, m) * (w[m] + s[m]) for m in L if m != l) for l in L}
    zeta0 = a0 + d0
    zeta = {l: sum(th(theta, l, m) * a[m] for m in L if m != l) + e[l] for l in L}
    eta = {l: z3 + sum(v[m] for m in L if m != l) for l in L}
    xi = {l: y[l] + sum(th(theta, l, m) * w[m] for m in L if m != l) for l in L}
    alpha = {l: sq + v[l] for l in L}
    beta = {l: x[l] + sum(th(theta, l, m) * s[m] for m in L if m != l) for l in L}
    S = {l: zeta[l] + 4 * alpha[l] * xi[l] + 4 * beta[l] * eta[l] + 4 * alpha[l] * beta[l] for l in L}
    gamma = {l: 4 * sq * (y[l] + x[l]) for l in L}
    delta = {l: 4 * s[l] * xi[l] for l in L}
    if sigma is None:
        sig0 = V['k0'] + 4 * H0
        sig = {l: V[f'k{l}'] + 4 * H[l] for l in L}
    else:
        sig0, sig = sigma['0'], {l: sigma[l] for l in L}
    return dict(L=L, sq=sq, s=s, a0=a0, d0=d0, z3=z3, x=x, y=y, a=a, w=w, v=v, e=e, A0=A0, A=A, H0=H0, H=H, zeta0=zeta0,
                zeta=zeta, eta=eta, xi=xi, alpha=alpha, beta=beta, S=S, gamma=gamma, delta=delta, sig0=sig0, sig=sig)


def rhs(N, D, theta):
    """Right-hand sides of R2 (everything except the left side c*s, sigma*x, ..., c*z3, c*y)."""
    L = D['L']; sq, s = D['sq'], D['s']
    A0, A, x, y, w, v = D['A0'], D['A'], D['x'], D['y'], D['w'], D['v']
    zeta0, zeta, eta, xi, S = D['zeta0'], D['zeta'], D['eta'], D['xi'], D['S']
    sig0, sig, gamma, delta = D['sig0'], D['sig'], D['gamma'], D['delta']
    R = {}
    R['At0'] = 16 * sq**2 * zeta0 + 16 * sq * sum(A[l] * (y[l] + x[l]) for l in L) \
        + 4 * sum(th(theta, l, m) * A[l] * A[m] for l in L for m in L if l < m)
    for l in L:
        R[f'At{l}'] = 16 * s[l]**2 * zeta[l] + 16 * s[l] * (A0 * eta[l] + A[l] * xi[l]) + 4 * A0 * A[l]
        R[f'L0_{l}'] = S[l] - sum(th(theta, l, m) * (A[m] + 4 * s[m] * eta[m]) for m in L if m != l)
        R[f'Lp{l}'] = D['d0'] + 4 * sum(w[m] * (y[m] + x[m]) for m in L) \
            + 4 * sum(th(theta, m, mm) * w[m] * w[mm] for m in L for mm in L if m < mm) \
            + 4 * sum(s[m] * xi[m] for m in L if m != l)
        R[f'Le{l}'] = S[l] - sum(th(theta, l, m) * A[m] for m in L if m != l) - 4 * sq * (y[l] + x[l])
    R['D0'] = sig0**2 * D['a0'] + 16 * sig0 * sum(s[m] * eta[m] * x[m] for m in L) \
        + 64 * sum(th(theta, m, mm) * s[m] * s[mm] * eta[m] * eta[mm] for m in L for mm in L if m < mm) - 16 * sq**2 * zeta0
    for l in L:
        R[f'D{l}'] = sig[l]**2 * D['a'][l] + 4 * sig[l] * (gamma[l] * w[l] + delta[l] * v[l]) + 4 * gamma[l] * delta[l] \
            - 16 * sum(th(theta, l, m) * s[m]**2 * zeta[m] for m in L if m != l)
    return R


def kappa_system(N, V, theta, masses):
    """The polynomials P_r (kappa form), as symbolic expressions, in the order C_l, At, L0, Lp, Le, D."""
    D = derived(N, V, theta, masses)
    R = rhs(N, D, theta)
    L = D['L']
    A0, A, sig0, sig = D['A0'], D['A'], D['sig0'], D['sig']
    c0 = 4 * A0 * sig0
    c = {l: 4 * A[l] * sig[l] for l in L}
    P = {}
    for l in L:
        P[f'C{l}'] = A0 * sig0 - A[l] * sig[l]
    P['At0'] = c0 * D['sq'] - R['At0']
    for l in L:
        P[f'At{l}'] = c[l] * D['s'][l] - R[f'At{l}']
    for l in L:
        P[f'L0_{l}'] = sig0 * D['x'][l] - R[f'L0_{l}']
    for l in L:
        P[f'Lp{l}'] = sig[l] * D['w'][l] - R[f'Lp{l}']
    for l in L:
        P[f'Le{l}'] = sig[l] * D['v'][l] - R[f'Le{l}']
    P['D0'] = c0 * D['z3'] - R['D0']
    for l in L:
        P[f'D{l}'] = c[l] * D['y'][l] - R[f'D{l}']
    return P


def rational_system(N, V, c, theta, masses):
    """Residuals 'left minus right' with c given, sigma = c/(4A)."""
    D0 = derived(N, V, theta, masses, sigma={'0': 0, **{l: 0 for l in range(1, N + 1)}})
    sig = {'0': c / (4 * D0['A0'])}
    for l in range(1, N + 1):
        sig[l] = c / (4 * D0['A'][l])
    D = derived(N, V, theta, masses, sigma=sig)
    R = rhs(N, D, theta)
    L = D['L']
    res = {'At0': c * D['sq'] - R['At0']}
    for l in L:
        res[f'At{l}'] = c * D['s'][l] - R[f'At{l}']
        res[f'L0_{l}'] = D['sig0'] * D['x'][l] - R[f'L0_{l}']
        res[f'Lp{l}'] = D['sig'][l] * D['w'][l] - R[f'Lp{l}']
        res[f'Le{l}'] = D['sig'][l] * D['v'][l] - R[f'Le{l}']
        res[f'D{l}'] = c * D['y'][l] - R[f'D{l}']
    res['D0'] = c * D['z3'] - R['D0']
    return res, D


def to_dict(expr, gens):
    """symbolic expression -> {exponent tuple: int} (integer coefficients required)."""
    p = sp.Poly(sp.expand(expr), *gens)
    out = {}
    for mon, co in p.terms():
        co = sp.Integer(co) if co.is_Integer else co
        if not co.is_Integer:
            raise ValueError(f'non-integer coefficient {co}')
        out[tuple(mon)] = int(co)
    return out
