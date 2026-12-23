# Curated by Paata Ivanisvili
# Audit of NOTE_A4.md: the inequalities (Q0), (Q1), (Q2) for the stored certificate with own code (coeffs.py, own table of the upper bound from the closed form of 6.2).
# Lower bound: the table of the author minus 0.04; upper bound: own table plus 0.02.  Floating point.
import numpy as np, sys, os
from coeffs import *
from upper import Kpm, exists, MU, MS
here = os.path.dirname(os.path.abspath(__file__)); cert = certificate(os.path.join(here, '../code_A4/certificate.txt')); T = np.loadtxt(os.path.join(here, '../code_A4/lower_table.txt'))
EU, EL = .02, .04
xs = np.linspace(0, 1.93, 78); lams = np.exp(np.linspace(np.log(.45), np.log(2.9), 40)); mps = np.linspace(.9, 2.45, 32)
fn = '/tmp/upper_audit_table.npy'
if os.path.exists(fn): tab = np.load(fn)
else:
    tab = np.full((len(lams), len(xs)), np.inf)
    for i, l in enumerate(lams):
        for k, x in enumerate(xs):
            vals = []
            for mp in mps:
                Kp, Km = Kpm(l, x, mp)
                if Kp > x + 1e-6 and Km > -x + 1e-6: vals.append((-np.log(2 * (Kp - x)) - np.log(2 * (Km + x)), mp))
            for v, mp in sorted(vals)[:6]:
                if exists(l, x, mp): tab[i, k] = v; break
    np.save(fn, tab)
def Uf(rho, x):
    """min over lambda of lam*pi+rho*ell_lam(x); ell linear between the nodes in x"""
    x = np.abs(x); k = np.minimum((x / (xs[1] - xs[0])).astype(int), len(xs) - 2); t = x / (xs[1] - xs[0]) - k
    with np.errstate(invalid='ignore'): e = np.where(t < 1e-12, tab[:, k], (1 - t) * tab[:, k] + t * tab[:, k + 1])
    return (lams[:, None] * np.pi + rho * e).min(0)
Lf = lambda rho: np.interp(np.log(rho), T[:, 0], T[:, 1])
N = 96; ps = np.arange(N) * np.pi / N
def Q(rho, X, nb=180):
    y = np.log(rho); zz, ll = zl(cert, y, X, ps); up = Uf(rho, np.sqrt(X) * np.cos(ps)) + EU; lo = Lf(rho) - EL; H = hat(zz)
    Nn = lambda h: (h * (up + lo) / 2).sum(-1) / N - (np.abs(h) * (up - lo) / 2).sum(-1) / N
    b = np.arange(nb) * np.pi / nb; c, s = np.cos(b), np.sin(b); Hb = np.outer(c * c, H[1]) + np.outer(s * s, H[2]) + np.outer(s * c, H[3])
    return ll[0] + Nn(H[0]) + (1 + cert.mu) * (rho - 1) ** 2 / X, (ll[1] * c * c + ll[2] * s * s + Nn(Hb)).min(), ll[3] + Nn(H[4])
if __name__ == '__main__':
    ny, nx = int(sys.argv[1]), int(sys.argv[2]); mn = [(9, None)] * 3
    for y in np.linspace(np.log(MU * 1.0005), np.log(MS * .99999), ny):
        rho = np.exp(y); Xm = rho ** 2 / MU ** 2 - 1
        for X in Xm * np.linspace(1e-3 if Xm > .01 else .1, 1, nx) ** 1.5:
            q = Q(rho, X)
            for i in range(3):
                if q[i] < mn[i][0]: mn[i] = (q[i], (rho, X))
    for i in range(3): print('Q%d minimum %.5f at rho %.4f X %.4f' % (i, mn[i][0], *mn[i][1]))
    print('grid', ny, 'x', nx, ', 180 directions beta, 96 nodes phi; upper bound + %.2f, lower bound - %.2f' % (EU, EL))
