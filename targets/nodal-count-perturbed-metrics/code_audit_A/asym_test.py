# Curated by Paata Ivanisvili
"""Hostile audit, numerical test (evidence only).

Metric g = exp(2F) g_0, F = eps*f + eps1*f1, f = (8/3)(x3^4 - x1^4) (mean over great circles b_2 = (z1^2-z3^2)(1+z2^2)),
f1 = random combination of ALL spherical harmonics of degree 1..5 with maximum 1.  No symmetry is left, so the counts are not
helped by parity classes.  Equation: -Delta_0 u = lam exp(2F) u, Galerkin in all spherical harmonics of degree <= L.

For every eigenfunction with sqrt(lam) in a window near n:
  D/(lam Area/4pi)           number of nodal domains (grid count, saddle rule by bilinear interpolation)
  mean, sd of b              mean and standard deviation of the quantized averaged function b_2(L/|L|)
                             (Theorem 5: one pair of tori <=> small sd; mixing of two pairs with levels E1, E2 <=> sd ~ |E1-E2|/2)
  <f>                        int f u^2 dA_g  (should be close to the mean of b, formula for the speed of the eigenvalue)
usage: asym_test.py eps eps1 n L half_window ppw seed
"""
import sys, time
import numpy as np
from scipy.linalg import eigh
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

eps, eps1 = float(sys.argv[1]), float(sys.argv[2])
n, L = int(sys.argv[3]), int(sys.argv[4])
hw, ppw, seed = float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
t0 = time.time()

def plm(L, x):
    s = np.sqrt(1 - x*x); P = {}
    pmm = np.full_like(x, np.sqrt(0.5))
    for m in range(L + 1):
        if m: pmm = pmm*s*np.sqrt((2*m + 1)/(2*m))
        P[m, m] = pmm
        if m < L: P[m + 1, m] = x*np.sqrt(2*m + 3)*pmm
        for l in range(m + 2, L + 1):
            a = np.sqrt((4*l*l - 1)/(l*l - m*m)); b = np.sqrt(((l - 1)**2 - m*m)/(4*(l - 1)**2 - 1))
            P[l, m] = a*(x*P[l - 1, m] - b*P[l - 2, m])
    return P

# axis e2; azimuth ph from x3 towards x1:  x3 = s cos ph, x1 = s sin ph, x2 = cos th   (right-handed frame e3, e1, e2)
idx = [(l, m) for l in range(L + 1) for m in range(-l, l + 1)]          # m>0: cos(m ph), m<0: sin(|m| ph)
pos = {lm: i for i, lm in enumerate(idx)}
def basis(P, ph):
    M = np.arange(L + 1)[:, None]*ph[None, :]
    C, S = np.cos(M)/np.sqrt(np.pi), np.sin(M)/np.sqrt(np.pi); C[0] /= np.sqrt(2)
    return C, S

rng = np.random.default_rng(seed)
c1 = {(l, m): rng.normal()/(1 + l) for l in range(1, 6) for m in range(-l, l + 1)}
def F_parts(x2, ph):
    s = np.sqrt(1 - x2*x2)[:, None]; x3, x1 = s*np.cos(ph)[None, :], s*np.sin(ph)[None, :]
    f = 8/3*(x3**4 - x1**4)
    P5 = plm(5, x2); f1 = 0
    for (l, m), c in c1.items():
        f1 = f1 + c*P5[l, abs(m)][:, None]*(np.cos(m*ph) if m >= 0 else np.sin(-m*ph))[None, :]
    return f, f1
xx, pp = np.linspace(-1, 1, 201), np.arange(400)*2*np.pi/400
f1max = np.abs(F_parts(xx, pp)[1]).max()

nt, npn = L + 14, 2*L + 28
x, w = np.polynomial.legendre.leggauss(nt); ph = np.arange(npn)*2*np.pi/npn
P = plm(L, x); C, S = basis(P, ph)
f, f1 = F_parts(x, ph); f1 = f1/f1max
W = np.exp(2*(eps*f + eps1*f1))
area = (w[:, None]*W).sum()*2*np.pi/npn
Y = np.empty((nt*npn, len(idx)))
for i, (l, m) in enumerate(idx):
    Y[:, i] = (P[l, abs(m)][:, None]*(C[m] if m >= 0 else S[-m])[None, :]).ravel()
q = (w[:, None]*np.ones(npn)[None, :]*2*np.pi/npn).ravel()
B = Y.T@(Y*(q*W.ravel())[:, None]); B = (B + B.T)/2
Bf = Y.T@(Y*(q*W.ravel()*f.ravel())[:, None])
del Y
A = np.diag([l*(l + 1.) for l, m in idx])
lam, V = eigh(A, B, subset_by_value=((n - hw)**2, (n + hw)**2))
print("# eps=%g eps1=%g n=%d L=%d: %d eigenvalues with |sqrt(lam)-n|<%g, Weyl %.1f, area/4pi %.4f, cluster width eps*n=%.1f, %.0f s"
      % (eps, eps1, n, L, len(lam), hw, 4*n*hw*area/(4*np.pi)/1.0, area/(4*np.pi), eps*n, time.time() - t0), flush=True)

# quantized b_2 = (z1^2 - z3^2)(1 + z2^2): L_{x'}=L_3, L_{y'}=L_1, L_{z'}=L_2;  L1^2 - L3^2 = -(L_+^2 + L_-^2)/2 on complex harmonics
def bhat(v):
    out = np.zeros(len(idx), complex)
    r2 = np.sqrt(.5)
    for l in range(1, L + 1):
        a = np.zeros(2*l + 1, complex)                       # complex coefficients, index m+l, Y_l^m = P_l^|m| e^{im ph}/sqrt(2pi) (sign (-1)^m for m>0)
        for m in range(1, l + 1):
            cc, ss = v[pos[l, m]], v[pos[l, -m]]
            a[l + m], a[l - m] = (-1)**m*(cc - 1j*ss)*r2, (cc + 1j*ss)*r2
        a[l] = v[pos[l, 0]]
        m = np.arange(-l, l + 1); J = l*(l + 1.)
        up = np.sqrt(np.maximum(0, J - m*(m + 1)))             # L_+ |m> = up |m+1>
        def T(a):
            pp_ = np.zeros_like(a); pp_[2:] = a[:-2]*up[:-2]*up[1:-1]
            mm_ = np.zeros_like(a); mm_[:-2] = a[2:]*up[:-2]*up[1:-1]
            return -(pp_ + mm_)/2/J
        z2 = 1 + m*m/J
        r = (T(a*z2) + z2*T(a))/2
        for k in range(1, l + 1):
            ap, am = (-1)**k*r[l + k], r[l - k]
            out[pos[l, k]], out[pos[l, -k]] = (ap + am)*r2, 1j*(ap - am)*r2
        out[pos[l, 0]] = r[l]
    return out.real

Nt, Np = int(n*ppw/2), n*ppw
th = (np.arange(Nt) + .5)*np.pi/Nt; Pg = plm(L, np.cos(th)); Cg, Sg = basis(Pg, (np.arange(Np) + .5)*2*np.pi/Np)
Pm = [np.array([Pg[l, m] for l in range(m, L + 1)]) for m in range(L + 1)]
def field(v):
    rc, rs = np.zeros((L + 1, Nt)), np.zeros((L + 1, Nt))
    for m in range(L + 1):
        rc[m] = np.array([v[pos[l, m]] for l in range(m, L + 1)])@Pm[m]
        if m: rs[m] = np.array([v[pos[l, -m]] for l in range(m, L + 1)])@Pm[m]
    return rc.T@Cg + rs.T@Sg
def count(u):
    p = u > 0; M = np.abs(u).max()
    a, ka = ndimage.label(p); b, kb = ndimage.label(~p); lab = np.where(p, a, b + ka) - 1; K = ka + kb; E = []
    s = p[:, 0] == p[:, -1]; E.append(np.stack([lab[s, 0], lab[s, -1]]))
    U, Q, G = [np.concatenate([z, z[:, :1]], 1) for z in (u, p, lab)]
    i, j = np.nonzero((Q[:-1, :-1] == Q[1:, 1:]) & (Q[:-1, 1:] == Q[1:, :-1]) & (Q[:-1, :-1] != Q[:-1, 1:]))
    d = U[i, j]*U[i + 1, j + 1] - U[i, j + 1]*U[i + 1, j]; k = d > 0
    E += [np.stack([G[i, j][k], G[i + 1, j + 1][k]]), np.stack([G[i, j + 1][~k], G[i + 1, j][~k]])]
    for row in (0, -1):
        for sg in (True, False):
            z = np.unique(lab[row][p[row] == sg])
            if len(z) and (p[row] == sg).all(): E.append(np.stack([np.full(len(z), z[0]), z]))
    E = np.concatenate(E, 1)
    nc, comp = connected_components(coo_matrix((np.ones(E.shape[1]), (E[0], E[1])), shape=(K, K)), directed=False)
    big = np.bincount(lab[np.abs(u) > 1e-9*M].ravel(), minlength=K) > 0
    return len(np.unique(comp[big]))
res = []
for k in range(len(lam)):
    v = V[:, k]; bv = bhat(v); nn = v@v; mb = v@bv/nn; sd = np.sqrt(max(0, bv@bv/nn - mb*mb))
    res.append((np.sqrt(lam[k]), count(field(v)), mb, sd, v@Bf@v))
R = np.array(res); d = R[:, 1]/(R[:, 0]**2*area/(4*np.pi))
gap = np.diff(R[:, 0]).min() if len(R) > 1 else 0
print("D/(lam Area/4pi): mean %.4f, median %.4f, max %.4f;  D/sqrt(lam): mean %.2f" % (d.mean(), np.median(d), d.max(), (R[:, 1]/R[:, 0]).mean()))
print("sd of b: median %.3f, 90%% quantile %.3f, max %.3f;   |mean b - <f>|: median %.3f, max %.3f" % (np.median(R[:, 3]), np.quantile(R[:, 3], .9), R[:, 3].max(), np.median(np.abs(R[:, 2] - R[:, 4])), np.abs(R[:, 2] - R[:, 4]).max()))
print("smallest gap of sqrt(lam) %.1e;  %.0f s" % (gap, time.time() - t0))
o = np.argsort(-R[:, 3])[:6]
print("largest sd: ", ["sqrt(lam)=%.3f D=%d mean b=%.2f sd=%.2f <f>=%.2f" % (R[i, 0], R[i, 1], R[i, 2], R[i, 3], R[i, 4]) for i in o])
