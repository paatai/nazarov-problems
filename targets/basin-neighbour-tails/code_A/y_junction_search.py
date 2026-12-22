# Curated by Paata Ivanisvili
# Search only (no proof): a junction of two flat crests of amplitude 1 into one flat crest of amplitude A = e^h,
# without critical points on the way up.  f = A P(z) + P(z e^{-i th}) + P(z e^{i th}) + sum c_k z^k (real c_k),
# P(z) = int_0^infty exp(zs - s^2/2) ds.  For given h we maximise the smallest speed |grad U| on the ascending path.
import sys
import numpy as np
from scipy.special import wofz
from scipy.optimize import minimize
RT = np.sqrt(np.pi / 2)
def P(z): return RT * wofz(-1j * z / np.sqrt(2))
def grad(z, p, h):
    th = p[0]; c = p[1:]
    A = np.exp(h); e = np.exp(1j * th)
    p0 = P(z); p1 = P(z / e); p2 = P(z * e)
    f = A * p0 + p1 + p2; df = A * (1 + z * p0) + (1 + z / e * p1) / e + (1 + z * e * p2) * e
    zk = 1.0
    for k, ck in enumerate(c):
        f += ck * zk
        if k + 1 < len(c): df += c[k + 1] * (k + 1) * zk
        zk = zk * z
    return np.conj(df / f) - z, f
def path(p, h, r0=2.6, r1=2.6, ds=0.05, keep=False):
    th = p[0]; z = r0 * np.exp(1j * th); mn = 9.; pts = []
    # start on the crest: relax sideways
    n = 1j * np.exp(1j * th)
    for _ in range(30):
        g, _f = grad(z, p, h); z += 0.4 * n * (g * np.conj(n)).real
    for i in range(400):
        g, f = grad(z, p, h); sp = abs(g)
        if keep: pts.append((z, sp, np.log(abs(f)) - abs(z) ** 2 / 2))
        mn = min(mn, sp)
        if sp < 1e-3: return -1 + z.real / 10, pts
        u = g / sp
        # signed: penalise motion back down the arm
        g2, _ = grad(z + 0.5 * ds * u, p, h); u2 = g2 / abs(g2)
        z = z + ds * u2
        if z.real > r1: return mn, pts
        if abs(z) > r0 + 0.3: return -2 , pts
    return -1.5 + z.real / 10, pts
if __name__ == '__main__':
    rng = np.random.default_rng(1)
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    x = np.array([2 * np.pi / 3] + [0.0] * K)
    h = 1.0
    best = None
    for h in (1.0, 0.7, 0.5, 0.4, 0.3, 0.25, 0.2, 0.17, 0.15, 0.13, 0.11, 0.09):
        best = None
        for trial in range(4):
            x0 = x + (0 if trial == 0 else 0.15) * rng.normal(size=x.size)
            r = minimize(lambda q: -path(q, h)[0], x0, method='Nelder-Mead', options=dict(maxfev=350, xatol=1e-3, fatol=1e-4))
            if best is None or r.fun < best.fun: best = r
        print('h=%.3f  A=%.3f  max-min speed=%.4f  theta=%.1f deg  c=%s' % (h, np.exp(h), -best.fun, np.degrees(best.x[0]), np.round(best.x[1:], 3)), flush=True)
        if best.fun < 0: x = best.x
