"""Hostile audit D: independent checks of Lemma SA and Theorem AH(b) (two atoms followed by a half-line).

(1) Closed form (Gradshteyn-Ryzhik 3.197.1 with nu = 1+sigma, mu = 1, rho = beta):
      Q(r) = c int_0^inf (u+r)^-beta u^sigma (1+u)^-1 du = A r^(1-sigma) 2F1(1, 1+sigma; 1+2 sigma; 1-r),
      A = c B(1+sigma, sigma).
    Checked against direct quadrature, then
      F(r) = A r^(1-sigma) [1 - 2F1(1, 1+sigma; 1+2sigma; 1-r)] - (r-1)^-beta
    is solved for r_* with the hypergeometric form only (no quadrature).
(2) Formula-free: psi(r) = W_{omega_{-1}}(-r) - W_{omega_{-1}}(0) by direct quadrature of the definition of the field
    (atom at -1 plus the density c u^sigma/(1+u) on (0, inf)), compared with k(1-r) - Q(r).
(3) Formula-free two-atom threshold: the 2x3 system of (5.2) assembled from directly computed fields, and the sign
    change of the first cross-product component n_0 located by bisection in s = (q-p_1)/(q-p_0).
"""
import mpmath as mp

mp.mp.dps = 30


def consts(beta):
    beta = mp.mpf(beta)
    s = beta / 2
    c = mp.sin(mp.pi * s) / mp.pi
    A = c * mp.beta(1 + s, s)
    return beta, s, c, A


def Q_hyp(r, beta):
    beta, s, c, A = consts(beta)
    return A * r ** (1 - s) * mp.hyp2f1(1, 1 + s, 1 + 2 * s, 1 - r)


def Q_quad(r, beta):
    beta, s, c, A = consts(beta)
    f = lambda u: (u + r) ** (-beta) * u ** s / (1 + u)
    return c * mp.quad(f, [0, 1, 10, 100, mp.inf])


def F_hyp(r, beta):
    beta, s, c, A = consts(beta)
    return A * r ** (1 - s) * (1 - mp.hyp2f1(1, 1 + s, 1 + 2 * s, 1 - r)) - (r - 1) ** (-beta)


def k(t, beta):
    return mp.sign(t) * abs(t) ** (-beta) if t != 0 else mp.mpf(0)


def field_diff_atom_screened(y, t, t0, beta):
    """W_{omega_y}(t) - W_{omega_y}(t0) for y < 0, t, t0 <= 0 (t, t0 != y unless equal to y),
    by direct quadrature of int [k(t - tau) - k(t0 - tau)] d omega_y(tau)."""
    beta, s, c, A = consts(beta)
    ay = abs(y)
    atom = k(t - y, beta) - k(t0 - y, beta)
    dens = lambda u: c * (u / ay) ** s / (u + ay)
    # for u > 0 >= t, t0:  k(t-u) - k(t0-u) = (u - t0)^-beta - (u - t)^-beta
    g = lambda u: ((u - t0) ** (-beta) - (u - t) ** (-beta)) * dens(u)
    pts = [0]
    if t == 0 or t0 == 0:
        # integrable singularity u^(sigma - beta) = u^(-sigma) at 0: substitute u = v^(1/(1-s))
        e = 1 / (1 - s)
        I0 = mp.quad(lambda v: g(v ** e) * e * v ** (e - 1), [0, 1])
    else:
        I0 = mp.quad(g, [0, 1])
    I1 = mp.quad(g, [1, 10, 100, 1000, mp.inf])
    return atom + I0 + I1


def psi_direct(r, beta):
    return field_diff_atom_screened(mp.mpf(-1), -mp.mpf(r), mp.mpf(0), beta)


def Psi_inf_direct(t, beta):
    """W_{t_+^sigma}(t) - W_{t_+^sigma}(0) for t < 0, direct quadrature."""
    beta, s, c, A = consts(beta)
    g = lambda u: (u ** (-beta) - (u - t) ** (-beta)) * u ** s
    e = 1 / (1 - s)
    I0 = mp.quad(lambda v: g(v ** e) * e * v ** (e - 1), [0, 1])
    I1 = mp.quad(g, [1, 10, 100, 1000, 10 ** 4, mp.inf])
    return I0 + I1


def n0_direct(sv, beta):
    """first cross-product component of the two rows of (5.2), atoms at -1 and -sv, from direct fields."""
    m01 = field_diff_atom_screened(-sv, mp.mpf(-1), mp.mpf(0), beta)   # Psi_{-s}(-1)
    m11 = field_diff_atom_screened(-sv, -sv, mp.mpf(0), beta)          # Psi_{-s}(-s) (self term k(0)=0)
    K0 = Psi_inf_direct(mp.mpf(-1), beta)
    K1 = Psi_inf_direct(-sv, beta)
    return m01 * K1 - K0 * m11


if __name__ == "__main__":
    for beta in ['0.3', '0.5', '0.8']:
        b = mp.mpf(beta)
        print(f"beta = {beta}")
        for r in ['0.5', '1', '2', '3.7', '25']:
            r = mp.mpf(r)
            print(f"  Q({r}): hyp = {mp.nstr(Q_hyp(r, b), 18)}, quad = {mp.nstr(Q_quad(r, b), 18)}")
        rs = mp.findroot(lambda r: F_hyp(r, b), mp.mpf('2.5'))
        print(f"  r_* (hypergeometric form) = {mp.nstr(rs, 15)},  p_* = 1 - 1/r_* = {mp.nstr(1 - 1 / rs, 12)},  F(2) = {mp.nstr(F_hyp(mp.mpf(2), b), 8)}")
        for r in ['0.3', '0.9', '1.5', '2', '10']:
            r = mp.mpf(r)
            beta_, s, c, A = consts(b)
            ps = k(1 - r, b) - Q_hyp(r, b)
            print(f"  psi({r}): direct field = {mp.nstr(psi_direct(r, b), 15)}, k(1-r)-Q(r) = {mp.nstr(ps, 15)}")
        # formula-free threshold in s
        lo, hi = 1 / (rs * mp.mpf('1.05')), 1 / (rs / mp.mpf('1.05'))
        flo, fhi = n0_direct(lo, b), n0_direct(hi, b)
        print(f"  n0_direct at s = 1/(1.05 r_*): {mp.nstr(flo, 8)};  at s = 1.05/r_*: {mp.nstr(fhi, 8)}")
        for _ in range(30):
            mid = (lo + hi) / 2
            fm = n0_direct(mid, b)
            if fm * flo > 0:
                lo, flo = mid, fm
            else:
                hi, fhi = mid, fm
        print(f"  formula-free threshold: 1/s = {mp.nstr(2 / (lo + hi), 12)}  (vs r_* = {mp.nstr(rs, 12)})")
