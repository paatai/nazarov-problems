"""Blind reconstruction F: my own (P_n) kappa-system for N lines, theta_lm as independent variables t_lm.

Unknowns (all positive on a (P_n) body):
  k0, k_l      kappa_0, kappa_l
  a0, d0       |C_0|, |N_0| - |C_0|           (N_0 = (Z + C_0)|E_3)
  x_l, y_l     h_{C_0}(J p_l), h_Z(J p_l)
  z3           h_Z(e_3)                        (index-free, despite the name)
  a_l, w_l, v_l |D_l|, h_{D_l}(p_l), h_{D_l}(e_3)
  e_l          |N_l| - sum_{m != l} theta_lm a_m (N_l = (Z + sum_{m != l} D_m)|p_l^perp)
  t_lm (l<m)   theta_lm = |p_l x p_m|, treated as independent variables
  sq, s_l      masses (variables, or set to 1)

Residuals (left side minus right side), with c replaced by 4 A_0 sigma_0 resp. 4 A_l sigma_l:
  C_l  = A0*sig0 - Al*sigl
  At0  = 4*A0*sig0*sq - [16 sq^2 zeta0 + 16 sq sum_l A_l (y_l+x_l) + 4 sum_{l<m} t_lm A_l A_m]
  At_l = 4*Al*sigl*s_l - [16 s_l^2 zeta_l + 16 s_l (A0 eta_l + A_l xi_l) + 4 A0 A_l]
  L0_l = sig0*x_l - [S_l - sum_{m!=l} t_lm (A_m + 4 s_m eta_m)]
  Lp_l = sigl*w_l - [h3 + 4 sum_{m!=l} s_m xi_m]
  Le_l = sigl*v_l - [S_l - sum_{m!=l} t_lm A_m - 4 sq (y_l + x_l)]
  D0   = 4*A0*sig0*z3 - [sig0^2 a0 + 16 sig0 sum_m s_m eta_m x_m + 64 sum_{m<m'} t s_m s_m' eta_m eta_m' - 16 sq^2 zeta0]
  D_l  = 4*Al*sigl*y_l - [sigl^2 a_l + 4 sigl (gam_l w_l + del_l v_l) + 4 gam_l del_l - 16 sum_{m!=l} t_lm s_m^2 zeta_m]
"""
import flint


def var_keys(N, masses=True):
    keys = [('k0',)] + [('k', l) for l in range(1, N + 1)]
    keys += [('a0',), ('d0',)]
    keys += [('x', l) for l in range(1, N + 1)]
    keys += [('y', l) for l in range(1, N + 1)]
    keys += [('z3',)]
    keys += [('a', l) for l in range(1, N + 1)]
    keys += [('w', l) for l in range(1, N + 1)]
    keys += [('v', l) for l in range(1, N + 1)]
    keys += [('e', l) for l in range(1, N + 1)]
    keys += [('t', l, m) for l in range(1, N + 1) for m in range(l + 1, N + 1)]
    if masses:
        keys += [('sq',)] + [('s', l) for l in range(1, N + 1)]
    return keys


def key_name(k):
    if len(k) == 1:
        return k[0]
    if k[0] == 't':
        return 't%d_%d' % (k[1], k[2])
    return '%s%d' % (k[0], k[1])


def key_indices(k):
    """line indices carried by a variable key"""
    return tuple(k[1:])


def eq_keys(N):
    E = [('C', l) for l in range(1, N + 1)]
    E += [('At0',)] + [('At', l) for l in range(1, N + 1)]
    E += [('L0', l) for l in range(1, N + 1)]
    E += [('Lp', l) for l in range(1, N + 1)]
    E += [('Le', l) for l in range(1, N + 1)]
    E += [('D0',)] + [('D', l) for l in range(1, N + 1)]
    return E


class System:
    def __init__(self, N, masses=True):
        self.N = N
        self.masses = masses
        self.keys = var_keys(N, masses)
        self.names = [key_name(k) for k in self.keys]
        self.index = {k: i for i, k in enumerate(self.keys)}
        self.ctx = flint.fmpz_mpoly_ctx.get(tuple(self.names), 'lex')
        gens = self.ctx.gens()
        self.g = {k: gens[i] for i, k in enumerate(self.keys)}
        self.one = self.ctx.from_dict({tuple([0] * len(self.keys)): 1})
        self.zero = self.one - self.one

    def v(self, *k):
        if k[0] == 't':
            l, m = k[1], k[2]
            if l > m:
                l, m = m, l
            return self.g[('t', l, m)]
        if not self.masses and k[0] in ('sq', 's'):
            return self.one
        return self.g[k]

    def residuals(self):
        N = self.N
        V = self.v
        L = range(1, N + 1)
        sq = V('sq')
        s = {l: V('s', l) for l in L}
        t = lambda l, m: V('t', l, m)
        a0, d0, z3, k0 = V('a0'), V('d0'), V('z3'), V('k0')
        x = {l: V('x', l) for l in L}
        y = {l: V('y', l) for l in L}
        a = {l: V('a', l) for l in L}
        w = {l: V('w', l) for l in L}
        vv = {l: V('v', l) for l in L}
        e = {l: V('e', l) for l in L}
        k = {l: V('k', l) for l in L}
        Z = self.zero
        pairs = [(l, m) for l in L for m in L if l < m]
        # derived quantities
        A0 = a0 + 4 * sum((s[l] * x[l] for l in L), Z) + 4 * sum((t(l, m) * s[l] * s[m] for l, m in pairs), Z)
        A = {l: a[l] + 4 * sq * w[l] + 4 * s[l] * vv[l] + 4 * sq * s[l] for l in L}
        H0 = z3 + sum((vv[l] for l in L), Z) + sq
        H = {l: y[l] + x[l] + sum((t(l, m) * (w[m] + s[m]) for m in L if m != l), Z) for l in L}
        sig0 = k0 + 4 * H0
        sig = {l: k[l] + 4 * H[l] for l in L}
        zeta0 = a0 + d0
        zeta = {l: sum((t(l, m) * a[m] for m in L if m != l), Z) + e[l] for l in L}
        eta = {l: z3 + sum((vv[m] for m in L if m != l), Z) for l in L}
        xi = {l: y[l] + sum((t(l, m) * w[m] for m in L if m != l), Z) for l in L}
        alpha = {l: sq + vv[l] for l in L}
        beta = {l: x[l] + sum((t(l, m) * s[m] for m in L if m != l), Z) for l in L}
        S = {l: zeta[l] + 4 * alpha[l] * xi[l] + 4 * beta[l] * eta[l] + 4 * alpha[l] * beta[l] for l in L}
        gam = {l: 4 * sq * (y[l] + x[l]) for l in L}
        dlt = {l: 4 * s[l] * xi[l] for l in L}
        h3 = d0 + 4 * sum((w[m] * (y[m] + x[m]) for m in L), Z) + 4 * sum((t(m, mm) * w[m] * w[mm] for m, mm in pairs), Z)
        P = {}
        for l in L:
            P[('C', l)] = A0 * sig0 - A[l] * sig[l]
        P[('At0',)] = 4 * A0 * sig0 * sq - (16 * sq ** 2 * zeta0 + 16 * sq * sum((A[l] * (y[l] + x[l]) for l in L), Z)
                                             + 4 * sum((t(l, m) * A[l] * A[m] for l, m in pairs), Z))
        for l in L:
            P[('At', l)] = 4 * A[l] * sig[l] * s[l] - (16 * s[l] ** 2 * zeta[l] + 16 * s[l] * (A0 * eta[l] + A[l] * xi[l])
                                                     + 4 * A0 * A[l])
        for l in L:
            P[('L0', l)] = sig0 * x[l] - (S[l] - sum((t(l, m) * (A[m] + 4 * s[m] * eta[m]) for m in L if m != l), Z))
        for l in L:
            P[('Lp', l)] = sig[l] * w[l] - (h3 + 4 * sum((s[m] * xi[m] for m in L if m != l), Z))
        for l in L:
            P[('Le', l)] = sig[l] * vv[l] - (S[l] - sum((t(l, m) * A[m] for m in L if m != l), Z) - 4 * sq * (y[l] + x[l]))
        P[('D0',)] = 4 * A0 * sig0 * z3 - (sig0 ** 2 * a0 + 16 * sig0 * sum((s[m] * eta[m] * x[m] for m in L), Z)
                                           + 64 * sum((t(m, mm) * s[m] * s[mm] * eta[m] * eta[mm] for m, mm in pairs), Z)
                                           - 16 * sq ** 2 * zeta0)
        for l in L:
            P[('D', l)] = 4 * A[l] * sig[l] * y[l] - (sig[l] ** 2 * a[l] + 4 * sig[l] * (gam[l] * w[l] + dlt[l] * vv[l])
                                                     + 4 * gam[l] * dlt[l]
                                                     - 16 * sum((t(l, m) * s[m] ** 2 * zeta[m] for m in L if m != l), Z))
        self.derived = dict(A0=A0, A=A, H0=H0, H=H, sig0=sig0, sig=sig, zeta0=zeta0, zeta=zeta, eta=eta, xi=xi,
                            alpha=alpha, beta=beta, S=S, gam=gam, dlt=dlt, h3=h3)
        return P

    def monomial(self, expdict):
        """expdict: varkey -> exponent; returns an fmpz_mpoly monomial"""
        ev = [0] * len(self.keys)
        for kk, ex in expdict.items():
            if kk[0] == 't' and kk[1] > kk[2]:
                kk = ('t', kk[2], kk[1])
            if not self.masses and kk[0] in ('sq', 's'):
                continue
            ev[self.index[kk]] += ex
        return self.ctx.from_dict({tuple(ev): 1})


def parse_var(name):
    """certificate variable name (indices 1..9) -> my key"""
    if name in ('k0', 'a0', 'd0', 'z3', 'sq'):
        return (name,)
    if name[0] == 't':
        return ('t', int(name[1]), int(name[2]))
    return (name[0], int(name[1:]))


def parse_eq(name):
    if name in ('At0', 'D0'):
        return (name,)
    if name.startswith('L0_'):
        return ('L0', int(name[3:]))
    if name.startswith('At'):
        return ('At', int(name[2:]))
    if name.startswith('Lp'):
        return ('Lp', int(name[2:]))
    if name.startswith('Le'):
        return ('Le', int(name[2:]))
    if name.startswith('C'):
        return ('C', int(name[1:]))
    if name.startswith('D'):
        return ('D', int(name[1:]))
    raise ValueError(name)
