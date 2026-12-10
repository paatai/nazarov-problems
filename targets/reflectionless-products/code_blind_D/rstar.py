"""Blind reconstruction D: threshold r_*(beta) for {p0} u {p1} u [q,inf) and independent checks.

Normalisation q = 0, p1 = -1, p0 = -r.  D = (0, inf), sigma = beta/2, c_beta = sin(pi sigma)/pi.
Screened atom at y < 0:  H_y = delta_y + P_D(., y) dx,  P_D(x, y) = c_beta (x/|y|)^sigma / (x - y).
F_y(x) := W_{H_y}(x) - W_{H_y}|_D = k(x - y) - G(x, y),  G(x, y) = int_D (tau - x)^{-beta} P_D(tau, y) dtau  (x < 0).
Half-line H_inf = x_+^sigma dx:  W_{H_inf}(p) - W_{H_inf}|_[0,inf) = D0 |p|^{1-sigma}.
Threshold function Phi(r) = r^{1-sigma} K - (r-1)^{-beta} - g(r, 1),  g(m, l) = G(-m, -l).
"""
import sys
import mpmath as mp

mp.mp.dps = 25


def consts(beta):
    s = beta / 2
    cb = mp.sin(mp.pi * s) / mp.pi
    K = cb * mp.beta(1 + s, s)
    K2 = mp.gamma(1 + s) / (mp.gamma(1 - s) * mp.gamma(1 + 2 * s))
    D0 = 2 * beta / (2 - beta) * mp.beta(1 + s, s)
    return s, cb, K, K2, D0


def quad_half(f, sing):
    """int_0^inf f, with breakpoints at the singular points and the tail [A, inf) done with tau = A e^u."""
    A = max([mp.mpf(4)] + [2 * abs(x) + 4 for x in sing])
    pts = sorted(set([mp.mpf(0)] + [x for x in sing if 0 < x < A] + [A]))
    head = mp.quad(f, pts)
    tail = mp.quad(lambda u: f(A * mp.exp(u)) * A * mp.exp(u), [0, 2, 8, 30, 120, 300, 700, 1500, 3000])
    return head + tail


def g_quad(beta, m, l):
    s, cb, *_ = consts(beta)
    f = lambda t: t**s * (t + m) ** (-beta) / (t + l)
    return cb * l ** (-s) * quad_half(f, [])


def g_hyp(beta, m, l):
    s, cb, K, *_ = consts(beta)
    return K * m ** (-beta) * mp.hyp2f1(beta, 1 + s, 1 + beta, 1 - mp.mpf(l) / m)


def Phi(beta, r, g=g_hyp):
    s, cb, K, K2, D0 = consts(beta)
    return r ** (1 - s) * K - (r - 1) ** (-beta) - g(beta, r, 1)


def rstar(beta):
    return mp.findroot(lambda r: Phi(beta, r), (mp.mpf('1.5'), mp.mpf(40)), solver='bisect' if False else 'anderson')


# ---------- independent check: direct quadrature of the field of the measure ----------
def field_diff_direct(beta, atoms, b, p, t):
    """W_nu(p) - W_nu(t) for nu = sum w delta_y + [sum w P_D(., y) + b x^sigma] dx on (0,inf),
    computed by direct quadrature of int [k(p - tau) - k(t - tau)] dnu(tau). Self-interaction excluded (k(0) = 0)."""
    s, cb, *_ = consts(beta)
    k = lambda x: (0 if x == 0 else mp.sign(x) * abs(x) ** (-beta))
    tot = mp.mpf(0)
    for (y, w) in atoms:
        tot += w * (k(p - y) - k(t - y))
    rho = lambda x: sum(w * cb * (x / abs(y)) ** s / (x - y) for (y, w) in atoms) + b * x**s
    integrand = lambda x: (k(p - x) - k(t - x)) * rho(x)
    sing = [x for x in (p, t) if x > 0]
    tot += quad_half(integrand, sing)
    return tot


def solve_two_atoms(beta, r):
    """Kernel of the 2x3 system M (w0, w1, b) = 0 with entries from the closed forms."""
    s, cb, K, K2, D0 = consts(beta)
    F = lambda y, x: (0 if x == y else mp.sign(x - y) * abs(x - y) ** (-beta)) - g_hyp(beta, -x, -y)
    p0, p1 = -mp.mpf(r), mp.mpf(-1)
    row0 = [F(p0, p0), F(p1, p0), D0 * abs(p0) ** (1 - s)]
    row1 = [F(p0, p1), F(p1, p1), D0 * abs(p1) ** (1 - s)]
    v = [row0[1] * row1[2] - row0[2] * row1[1], row0[2] * row1[0] - row0[0] * row1[2], row0[0] * row1[1] - row0[1] * row1[0]]
    return row0, row1, v


if __name__ == '__main__':
    out = []
    for beta in [mp.mpf('0.05'), mp.mpf('0.2'), mp.mpf('0.5'), mp.mpf('0.8'), mp.mpf('0.95')]:
        s, cb, K, K2, D0 = consts(beta)
        # closed forms vs quadrature
        e1 = abs(K - K2)
        e2 = max(abs(g_quad(beta, m, l) - g_hyp(beta, m, l)) for (m, l) in [(1, 1), (2, 1), (1, 2), (5, 1), (1, 5)])
        rs = mp.findroot(lambda r: Phi(beta, r), mp.mpf(3)) if beta > 0.1 else mp.findroot(lambda r: Phi(beta, r), mp.mpf('2.1'))
        phi2 = Phi(beta, 2)
        bound = K * (2 ** (1 - s) - 2 ** (-beta)) - 1
        out.append((beta, K, e1, e2, phi2, bound, rs))
        print(f"beta={mp.nstr(beta,3)} K={mp.nstr(K,12)} |K-K2|={mp.nstr(e1,3)} max|gquad-ghyp|={mp.nstr(e2,3)} "
              f"Phi(2)={mp.nstr(phi2,10)} bound={mp.nstr(bound,10)} r*={mp.nstr(rs,12)} p*=1-1/r*={mp.nstr(1-1/rs,12)}")
        sys.stdout.flush()
    # monotonicity of Phi on a grid, beta = 0.5
    beta = mp.mpf('0.5')
    grid = [1 + mp.mpf(j) / 20 for j in range(1, 400)]
    vals = [Phi(beta, r) for r in grid]
    print('Phi increasing on grid (beta=0.5):', all(vals[i] < vals[i + 1] for i in range(len(vals) - 1)))
    # independent check of reflectionlessness for r slightly above r*, beta = 0.5
    rs = mp.findroot(lambda r: Phi(beta, r), mp.mpf(3))
    for r in [rs * mp.mpf('1.2'), rs * 2]:
        row0, row1, v = solve_two_atoms(beta, r)
        w0, w1, b = [x / v[2] for x in v]
        print(f"r={mp.nstr(r,8)}: (w0,w1,b) = ({mp.nstr(w0,10)}, {mp.nstr(w1,10)}, 1)")
        atoms = [(-r, w0), (mp.mpf(-1), w1)]
        for (p, t) in [(-r, mp.mpf('0.5')), (mp.mpf(-1), mp.mpf('0.5')), (mp.mpf('0.5'), mp.mpf(3)), (mp.mpf('0.1'), mp.mpf(20))]:
            print(f"   W({mp.nstr(p,6)}) - W({mp.nstr(t,6)}) direct quadrature = {mp.nstr(field_diff_direct(beta, atoms, 1, p, t), 6)}")
    # below threshold: kernel vector has w0 < 0
    r = rs * mp.mpf('0.9')
    row0, row1, v = solve_two_atoms(beta, r)
    print(f"r={mp.nstr(r,8)} (below r*): normalised kernel (w0,w1,b) = ({mp.nstr(v[0]/v[2],8)}, {mp.nstr(v[1]/v[2],8)}, 1)")
