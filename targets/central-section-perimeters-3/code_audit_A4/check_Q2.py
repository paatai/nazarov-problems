# Curated by Paata Ivanisvili
# Audit: the inequalities (Q0)-(Q2) for certificate_Q.txt with the tables and the region of PLANAR_INTERFACE.md, version 2 (mu_*=0.62, L_table-0.02, U_table+0.01), own code, floating point.
import numpy as np, sys, os
from coeffs import *
from search_lower import beta
MU, MS = float(os.environ.get('MUSTAR', '.62')), np.sqrt(np.pi ** 2 / 4 - 1); here = os.path.dirname(os.path.abspath(__file__)); cert = certificate_w(os.path.join(here, '../code_A4/certificate_Q.txt'))
L = [l.split() for l in open(os.path.join(here, '../code_A4/planar_tables.txt')) if l[0] != '#']; t = np.array(L[0], float); B = np.array(L[1:], float); rn, LT, UTb = B[:, 0], B[:, 1], B[:, 2:]
N = 128; ps = np.arange(N) * np.pi / N; bb = np.arange(360) * np.pi / 360; cb, sb = np.cos(bb), np.sin(bb)
def Xmax(r): x = r * r / MU ** 2 - 1; return min(x, (r / beta(r)) ** 2) if r >= 1 else x
def Q(rho, X):
    zz, ll = zl(cert, np.log(rho), X, ps); a = min(max(np.searchsorted(rn, rho, side='right') - 1, 0), len(rn) - 2); u = (rho - rn[a]) / (rn[a + 1] - rn[a]); tt = X * np.cos(ps) ** 2
    up = (1 - u) * np.interp(tt, t, UTb[a]) + u * np.interp(tt, t, UTb[a + 1]) + .01; lo = (1 - u) * LT[a] + u * LT[a + 1] - .02; H = hat(zz)
    Nn = lambda h: ((h * (up + lo) - np.abs(h) * (up - lo)) / 2).sum(-1) / N; Hb = np.outer(cb ** 2, H[1]) + np.outer(sb ** 2, H[2]) + np.outer(sb * cb, H[3])
    return ll[0] + Nn(H[0]) + (1 + cert.mu) * (rho - 1) ** 2 / X, (ll[1] * cb ** 2 + ll[2] * sb ** 2 + Nn(Hb)).min(), ll[3] + Nn(H[4])
if __name__ == '__main__':
    mn = [(9, None)] * 3; ny, nx = int(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(0)
    pts = [(r, X) for r in np.linspace(MU + 1e-4, MS - 1e-7, ny) for X in Xmax(r) * np.linspace(1e-4, 1, nx)] + [(r, Xmax(r) * rng.random()) for r in rng.uniform(MU + 1e-4, MS - 1e-7, ny * nx // 2)]
    for r, X in pts:
        q = Q(r, X)
        for i in range(3):
            if q[i] < mn[i][0]: mn[i] = (q[i], (r, X))
    import hashlib; print('md5 certificate_Q.txt', hashlib.md5(open(os.path.join(here, '../code_A4/certificate_Q.txt'), 'rb').read()).hexdigest(), ' planar_tables.txt', hashlib.md5(open(os.path.join(here, '../code_A4/planar_tables.txt'), 'rb').read()).hexdigest())
    print('mu = %.4f; region X <= min(rho^2/%.2f^2-1, (rho/beta)^2 for rho>=1); %d points, 360 directions beta, %d nodes phi' % (cert.mu, MU, len(pts), N))
    for i in range(3): print('Q%d minimum %.5f at rho %.4f X %.4f' % (i, mn[i][0], *mn[i][1]))
