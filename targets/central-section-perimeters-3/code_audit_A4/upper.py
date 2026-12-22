# Curated by Paata Ivanisvili
# Audit of NOTE_A4.md, 6.2: closed form of the upper bound, existence of the extremal (|zeta|<pi/2, z_*>0), attainment.
import numpy as np
from scipy.optimize import minimize
MU, MS = .56, np.sqrt(np.pi ** 2 / 4 - 1)
gx, gw = np.polynomial.legendre.leggauss(60)
def Kint(lam, a, b):
    m = .5 * (a + b) + .5 * (b - a) * gx; return .5 * (b - a) * (gw * np.exp(lam * np.sin(m)) * np.sin(m)).sum()
def Kpm(lam, x, mp):
    t = np.arctan(x); xh = x / np.sqrt(1 + x * x)
    return lam * np.exp(lam * xh) * Kint(lam, -t, mp), lam * np.exp(-lam * xh) * Kint(lam, t, np.pi - mp)
def half(lam, x, mend, K, n=400):
    """extremal of one half with slope x (rho0=1): returns points (z,s), zeta along the curve, length, value of int (rho-1)/sin r"""
    t = np.arctan(x); xh = x / np.sqrt(1 + x * x); zs = 1 / (K - x); m = np.linspace(-t, mend, n)
    z = zs * np.exp(lam * (np.sin(m) + xh)); ds = np.array([0.] + [Kint2(lam, xh, zs, m[i], m[i + 1]) for i in range(n - 1)]); s = 1 + x * zs - np.cumsum(ds)
    r = np.arctan2(z, s); return m, z, s, r - m
def Kint2(lam, xh, zs, a, b, g=np.polynomial.legendre.leggauss(6)):
    q = .5 * (a + b) + .5 * (b - a) * g[0]; return .5 * (b - a) * (g[1] * lam * zs * np.exp(lam * (np.sin(q) + xh)) * np.sin(q)).sum()
def exists(lam, x, mp, tol=1e-3):
    Kp, Km = Kpm(lam, x, mp)
    if not (Kp > x + 1e-9 and Km > -x + 1e-9 and 0 < mp < np.pi): return False
    for (xx, me, K) in ((x, mp, Kp), (-x, np.pi - mp, Km)):
        if me <= -np.arctan(xx): return False
        m, z, s, ze = half(lam, xx, me, K, 200)
        if np.abs(ze).max() >= np.pi / 2 - tol: return False
    return True
def bound(lam, x, mp, r0):
    Kp, Km = Kpm(lam, x, mp)
    if not (Kp > x and Km > -x): return np.inf
    return lam * np.pi - r0 * np.log(2 * (Kp - x)) - r0 * np.log(2 * (Km + x))
def U(r0, x, full=False):
    """minimum of the bound over (lambda, m_+) among parameters for which the extremal exists"""
    best = (np.inf, None)
    for l0 in (.7, 1., 1.4, 2., 2.8, 4.):
        for m0 in (np.pi / 2, 1.2, 1.9):
            f = lambda q: bound(np.exp(q[0]), x, q[1], r0) if 0.02 < q[1] < np.pi - .02 and -3 < q[0] < 3 else 1e3
            R = minimize(f, [np.log(l0), m0], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-11, maxiter=600))
            if R.fun < best[0] - 1e-9 and exists(np.exp(R.x[0]), x, R.x[1]): best = (R.fun, (np.exp(R.x[0]), R.x[1]))
    return best if full else best[0]
if __name__ == '__main__':
    print('closed form against the curve: rho0=1, random lam, x, m_+ ; [int (rho-1)/sin r + ... - lam*length] of the two halves')
    rng = np.random.default_rng(0)
    for _ in range(6):
        while True:
            lam, x, mp = rng.uniform(.7, 2.5), rng.uniform(0, 1.6), rng.uniform(1.1, 2.0)
            if exists(lam, x, mp): break
        Kp, Km = Kpm(lam, x, mp); tot = 0; ends = []
        for xx, me, K in ((x, mp, Kp), (-x, np.pi - mp, Km)):
            m, z, s, ze = half(lam, xx, me, K, 4000); r = np.arctan2(z, s); rho = np.hypot(z, s)
            zs = z[0]; line = np.log(np.sin(r[0]) / np.cos(r[0] + np.arctan(xx))) - np.log(np.tan(r[0] / 2)) - np.log(2) + np.log(np.cos(np.arctan(xx)))
            val = line + np.trapezoid((rho - 1) / np.sin(r), r); leng = np.hypot(zs, xx * zs) + np.trapezoid(lam * z, m); tot += val - lam * leng; ends.append((rho[-1], np.sin(ze[-1])))
        corr = lam * (ends[0][0] * ends[0][1] + ends[1][0] * ends[1][1])       # end terms (cancel if the two end radii agree)
        print('lam %.3f x %.3f m+ %.3f  curve %.8f  closed form %.8f  end radii %.4f %.4f' % (lam, x, mp, tot + corr, -np.log(2 * (Kp - x)) - np.log(2 * (Km + x)), ends[0][0], ends[1][0]))
    print('U(rho0,x) = min over parameters with an existing extremal; x up to sqrt(rho0^2/mu^2-1)')
    for r0 in (.5601, .6, .7, .8, .9, 1., 1.1, 1.15, 1.19, MS):
        xm = np.sqrt(r0 ** 2 / MU ** 2 - 1); row = []
        for x in np.linspace(0, xm, 6):
            u, p = U(r0, x, True); row.append('%.3f:%.4f(%s)' % (x, u, '-' if p is None else '%.2f,%.2f' % p))
        print('rho0 %.4f ' % r0, '  '.join(row))
