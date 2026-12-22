# Curated by Paata Ivanisvili
# Search only (no proof).  Junction of two flat crests (amplitude 1) into one flat crest (amplitude A):
# f = A P(z) + P(z e^{-i th}) + P(z e^{i th}) + sum c_k z^k.  On the axis f' - x f > 0 is linear in (A, c).
import sys
import numpy as np
from scipy.special import wofz
from scipy.optimize import linprog
RT = np.sqrt(np.pi / 2)
def P(z): return RT * wofz(-1j * z / np.sqrt(2))
def lp(th, xa, K, s0, xb=3.4, n=80):
    x = np.linspace(xa, xb, n); g = np.exp(-x * x / 2); e = np.exp(1j * th)
    # columns A, c_0.. ; rows: (f' - (x+s0) f) e^{-x^2/2} >= 0
    c1 = P(x / e); fd = 2 * c1.real; dfd = 2 * ((1 + x / e * c1) / e).real
    p0 = P(x).real; cols = [((1 + x * p0) - (x + s0) * p0) * g]; val = [p0 * g]
    for k in range(K):
        cols.append(((k * x ** (k - 1) if k else 0 * x) - (x + s0) * x ** k) * g); val.append(x ** k * g)
    M = np.array(cols).T; V = np.array(val).T
    r = linprog([1] + [0] * K, A_ub=np.vstack([-M, -V]), b_ub=np.concatenate([(dfd - (x + s0) * fd) * g, fd * g - 0.7]),
                bounds=[(0.5, 9)] + [(-3, 3)] * K, method='highs')
    return r
def grad(z, th, A, c):
    e = np.exp(1j * th); p0 = P(z); p1 = P(z / e); p2 = P(z * e)
    f = A * p0 + p1 + p2; df = A * (1 + z * p0) + (1 + z / e * p1) / e + (1 + z * e * p2) * e
    for k, ck in enumerate(c): f += ck * z ** k; df += ck * k * z ** (k - 1) if k else 0
    return np.conj(df / f) - z, f
def path(th, A, c, r0=2.6, r1=2.6, ds=0.03):
    z = r0 * np.exp(1j * th); n = 1j * np.exp(1j * th); mn = 9.; out = []
    for _ in range(40):
        g, f = grad(z, th, A, c); z += 0.4 * n * (g * np.conj(n)).real
    for i in range(400):
        g, f = grad(z, th, A, c); sp = abs(g); mn = min(mn, sp); out.append((z, sp, np.log(abs(f)) - abs(z) ** 2 / 2))
        if sp < 2e-3 or abs(z) > r0 + .4: return 0, z, out
        g2, _ = grad(z + .5 * ds * g / sp, th, A, c); z += ds * g2 / abs(g2)
        if z.real > r1: return mn, z, out
    return 0, z, out
if __name__ == '__main__':
    s0 = 0.01
    for K in (0, 2, 4, 6):
        for xa in (-0.2, 0.0, 0.2, 0.4):
            row = []
            for deg in range(95, 171, 5):
                r = lp(np.radians(deg), xa, K, s0)
                if r.status == 0:
                    A = r.x[0]; mn, z, out = path(np.radians(deg), A, r.x[1:]); row.append('%d:%.3f%s' % (deg, np.log(A), '*' if mn > 0 else ''))
                else: row.append('%d:--' % deg)
            print('K=%d xa=%.1f  h by angle (* = path ok): %s' % (K, xa, ' '.join(row)), flush=True)
