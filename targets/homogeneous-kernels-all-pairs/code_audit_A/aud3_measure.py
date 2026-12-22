# Curated by Paata Ivanisvili
# Hostile audit A (evidence only): Proposition 7.3 on a random Cantor measure of non-integer dimension s in R^4 (4096 points, unit mass):
# ratio of (1/3) int_U N dnu^3 to the truncated Wolff energy W_delta, for several kappa, and the size of the form of G.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
d, s, lev = 4, 3.5, 3; a = (s-3)/2; lam = 2.0**(-d/s)
pts = np.zeros((1, d)); size = 1.0
corner = np.array(np.meshgrid(*[[0, 1]]*d)).reshape(d, -1).T
for _ in range(lev):                                   # each cube -> 2^d cubes of side lam*size at random places inside the 2^d halves
    off = corner[None]*0.5+rng.random((len(pts), 2**d, d))*(0.5-lam)
    pts = (pts[:, None, :]+size*off).reshape(-1, d); size *= lam
pts += size*rng.random(pts.shape); n = len(pts); delta = 0.5*size
def chi(t):
    t = np.clip(2*t, 0, 1); f = lambda u: np.exp(-1/np.maximum(u, 1e-9)); return f(1-t)/(f(1-t)+f(t))
def dist(X): return np.sqrt(np.maximum(((X[:, None]-pts[None])**2).sum(-1), 0))
D = np.sqrt(np.maximum(np.add.outer((pts**2).sum(1), (pts**2).sum(1))-2*pts@pts.T, 0)).astype(np.float32)
m = 12; idx = rng.choice(n, m, replace=False); kaps = (.12, .03, .0075, .001875); res = np.zeros(len(kaps)); G3 = 0.
rr = np.geomspace(delta, 40, 400)
Dx = dist(pts[rng.choice(n, 400, replace=False)])
th = np.array([(Dx < r).mean(1)*r**(-s) for r in rr]); lr = np.log(rr); W = np.sum((th[1:]**2+th[:-1]**2)/2*np.diff(lr)[:, None], axis=0).mean(); Lam = th.max()
for i in idx:
    u = pts-pts[i]; p = np.sqrt((u**2).sum(1)); ok = p > delta; u, p = u[ok], p[ok]; c = (u@u.T)/np.outer(p, p); R = D[np.ix_(ok, ok)].astype(float)
    U = R > delta; R = np.where(U, R, 1.0); P = p[:, None]*np.ones_like(R); Q = P.T
    sx2 = np.maximum(1-np.clip(c, -1, 1)**2, 1e-14); area = P*Q*np.sqrt(sx2)
    tot = np.zeros((len(kaps),)+R.shape); g = np.zeros_like(R)          # sums over the three vertices of T_D (for each kappa) and of T_G
    for (A, B, C) in ((P, Q, R), (P, R, Q), (Q, R, P)):
        cc = np.clip((A*A+B*B-C*C)/(2*A*B), -1, 1); s2 = np.maximum((area/(A*B))**2, 1e-14); omc = s2/(1+np.abs(cc)); T = (A*B)**(-s)*4*cc*s2**(-a); g += T
        for k, kap in enumerate(kaps):
            w = omc < kap                                  # D = 0 elsewhere
            tot[k][w] += T[w]*(1-chi((kap-omc[w])/kap))
    G3 += (g*U).sum()/3/n**2; res += np.array([(np.maximum(t, 0)*U).sum() for t in tot])/3/n**2
print(f'd={d} s={s} points={n} delta={delta:.4f}: sup theta={Lam:.2f}, W_delta={W:.2f} (400 centres), form of G (1/3 int_U sum_v T_G)={G3/m:.2f}, {m} centres x')
print('   kappa:                 ', '  '.join('%.5f' % k for k in kaps)); print('   (1/3) int_U N / W_delta:', '  '.join('%.4f ' % (r/m/W) for r in res)); print('   the same divided by kappa:', '  '.join('%.2f' % (r/m/W/k) for r, k in zip(res, kaps)))
