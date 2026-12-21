# Audit check of Lemma 1 (almost monotone frequency) on a non-Euclidean metric in geodesic polar coordinates.
# h = dr^2 + r^2 b(r,theta), n = 3, axisymmetric about the x_1-axis:
#     b = e^{2 p(r,t)} dt^2 + e^{2 q(r,t)} sin^2 t dphi^2,   p, q = O(r^2),   p = q at the poles.
# Solve Delta_h w = 0, w(0) = 0, for axisymmetric w by a spectral method in t (Legendre) and an ODE in s = log r,
# then compare the two sides of the identities used in the proof:
#   (I1) D_t = P - (n-2) D + R      (exact)
#   (I2) P - R = -(n-2) D + O(eps) D (Pohozaev-type identity with error eps ~ |grad h| r)
#   (I3) (log N)_t >= -C eps.
# Numerical evidence only.
import numpy as np
from numpy.polynomial.legendre import leggauss, Legendre
from scipy.integrate import solve_ivp

J = 26                       # Legendre modes
xg, wg = leggauss(80)        # x = cos t
P = np.array([Legendre.basis(j)(xg) for j in range(J)])
dP = np.array([Legendre.basis(j).deriv()(xg) for j in range(J)])      # d/dx
nrm = np.array([2 / (2 * j + 1) for j in range(J)])


def metric(r, eps):
    # p = eps r^2 a(x), q = eps r^2 c(x), a(+-1) = c(+-1)
    a = 0.7 * xg + 0.3 * xg ** 2
    c = a + 0.8 * (1 - xg ** 2)
    p, q = eps * r ** 2 * a, eps * r ** 2 * c
    return p, q, 2 * p, 2 * q          # p, q, r p_r, r q_r


def split(r, eps):
    """weak form in x: int w_tt v m + w_t v m (1 + (p+q)_s) - m e^{-2p} (1-x^2) w_x v_x = 0, m = e^{p+q}."""
    p, q, pt, qt = metric(r, eps)
    m = np.exp(p + q)
    M = (P * (wg * m)) @ P.T
    A = (P * (wg * m * (1 + pt + qt))) @ P.T
    K = (dP * (wg * m * np.exp(-2 * p) * (1 - xg ** 2))) @ dP.T
    return M, A, K


def solve(eps, c0, s0, s1, ns):
    # start near the origin with a combination of homogeneous harmonics (the metric is Euclidean up to O(r^2))
    r0 = np.exp(s0)
    y0 = np.concatenate([c0 * r0 ** np.arange(J), np.arange(J) * c0 * r0 ** np.arange(J)])

    def rhs(s, y):
        u, v = y[:J], y[J:]
        M, A, K = split(np.exp(s), eps)
        return np.concatenate([v, np.linalg.solve(M, -A @ v - K @ u)])
    ss = np.linspace(s0, s1, ns)
    sol = solve_ivp(rhs, (s0, s1), y0, method='LSODA', t_eval=ss, rtol=1e-11, atol=1e-300)
    return ss, sol.y


def quantities(ss, Y, eps):
    out = []
    for s, y in zip(ss, Y.T):
        r = np.exp(s)
        p, q, pt, qt = metric(r, eps)
        m = np.exp(p + q)
        w, wt, wx = y[:J] @ P, y[J:] @ P, y[:J] @ dP
        H = np.sum(wg * m * w * w)
        D = np.sum(wg * m * w * wt)
        PP = np.sum(wg * m * wt * wt)
        R = np.sum(wg * m * np.exp(-2 * p) * (1 - xg ** 2) * wx * wx)
        out.append((r, H, D, PP, R))
    return np.array(out)


rng = np.random.default_rng(1)
print('eps, max|I1 rel. error|, max |P-R+D|/(D r^2 eps), min (log N)_s/(eps r^2), max same, N range')
for eps in (0.0, 0.01, 0.05, 0.1):
    for trial in range(3):
        c0 = np.zeros(J)
        k = rng.integers(1, 12, size=4)
        c0[k] = rng.normal(size=4) * 0.6 ** (-k)
        ss, Y = solve(eps, c0, np.log(1e-2), np.log(1.6), 700)
        Q = quantities(ss, Y, eps)
        r, H, D, PP, R = Q.T
        h = ss[1] - ss[0]
        Dt = np.gradient(D, h, edge_order=2)
        sl = slice(5, -5)
        i1 = np.max(np.abs(Dt - (PP - D + R))[sl] / (PP + R)[sl])
        N = D / H
        lN = np.gradient(np.log(N), h, edge_order=2)
        e = max(eps, 1e-9) * r ** 2
        i2 = np.max((np.abs(PP - R + D) / (D * e))[sl]) if eps > 0 else np.max((np.abs(PP - R + D) / D)[sl])
        i3 = (np.min((lN / e)[sl]), np.max((lN / e)[sl])) if eps > 0 else (np.min(lN[sl]), np.max(lN[sl]))
        print(eps, '%.1e' % i1, '%.3g' % i2, '%.3g %.3g' % i3, 'N: %.3f -> %.3f' % (N[5], N[-5]), 'D>0:', bool(np.all(D > 0)))
