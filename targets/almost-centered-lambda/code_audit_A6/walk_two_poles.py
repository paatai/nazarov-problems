# Curated by Paata Ivanisvili
"""Lemma B of constructor_A6.md: pointwise positivity of W_1 for TWO poles y = (0,0,+-h) on an axis (deterministic, axisymmetric; evidence only).
W solves W = m + (W P) 1_G.  Unknown: W on a grid in (rho, z), z -> -z symmetric.  The kernel is integrated by quasi-random points of the unit ball:
(W P)(x) = int W(x') 1{|x - x'| < r(x')} / |B(0, r(x'))| dx' is computed by pushing the mass of each cell forward (Nystrom, Galerkin in the cells).
Parameters: Lambda = 1.5 (L = 4), s = 1, d = 16 = 4 L s, G = B(0, R_G) with R_G = 5 d (instead of 20 d, to keep the grid small), step 0.25 max(delta, s)."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.stats import qmc
s, Lam, eps = 1.0, 1.5, .25; L = 2*Lam + 1; d = 4*L*s; RG = 5*d; h = L*s + .5          # poles at distance 2h >= 2 L s

def grid1(c):                                      # graded towards the pole on the z-axis
    a = [0.0]
    while a[-1] < RG: a.append(a[-1] + max(.12, .06*abs(a[-1] + 1e-9 - c)))
    return np.array(a)
gz = np.unique(np.round(np.concatenate([h - grid1(0)[grid1(0) < h], [0], h + grid1(0)]), 9)); gz = gz[(gz >= 0) & (gz <= RG*1.001)]
gr = grid1(0); gr = gr[gr <= RG*1.05]
nr, nz = len(gr) - 1, len(gz) - 1
rc, zc = (gr[:-1] + gr[1:])/2, (gz[:-1] + gz[1:])/2
Rm, Zm = np.meshgrid(rc, zc, indexing='ij'); vol = np.pi*(gr[1:]**2 - gr[:-1]**2)[:, None]*(gz[1:] - gz[:-1])[None, :]*2      # both halves
inG = (Rm**2 + Zm**2 < RG**2).ravel()
delta = np.sqrt(Rm**2 + (Zm - h)**2); rad = eps*np.maximum(delta, s)
q = qmc.Sobol(6, seed=1).random(512)
U = np.sqrt(1 - (2*q[:, 0] - 1)**2); step = (q[:, 2]**(1/3))[:, None]*np.c_[U*np.cos(2*np.pi*q[:, 1]), U*np.sin(2*np.pi*q[:, 1]), 2*q[:, 0] - 1]
def cell(x, y, z):
    r = np.hypot(x, y); z = np.abs(z); i = np.searchsorted(gr, r, 'right') - 1; k = np.searchsorted(gz, z, 'right') - 1
    return np.where((i < nr) & (k < nz) & (r*r + z*z < RG**2), i*nz + k, -1)
rows, cols = [], []
idx = np.nonzero(inG)[0]
for b in range(0, len(idx), 4000):
    j = idx[b:b + 4000]; i, k = j//nz, j % nz
    # start uniformly in the cell (jitter), step uniform in the ball
    r0 = np.sqrt(gr[i][:, None]**2 + (gr[i + 1]**2 - gr[i]**2)[:, None]*q[None, :, 3]); z0 = gz[k][:, None] + (gz[k + 1] - gz[k])[:, None]*q[None, :, 4]
    de = np.sqrt(r0**2 + (z0 - h)**2); rr = eps*np.maximum(de, s)
    c = cell(r0 + rr*step[None, :, 0], rr*step[None, :, 1], z0 + rr*step[None, :, 2])
    rows.append(np.repeat(j, c.shape[1])); cols.append(c.ravel())
rows, cols = np.concatenate(rows), np.concatenate(cols); ok = cols >= 0
P = sp.csr_matrix((np.full(ok.sum(), 1/512), (rows[ok], cols[ok])), shape=(nr*nz, nr*nz))                                         # masses: mu -> mu P
A = sp.identity(nr*nz, format='csc') - P.T.tocsc()
def mass(points):                                   # cell masses of a point cloud (symmetrized)
    c = cell(points[:, 0], points[:, 1], points[:, 2]); return np.bincount(c[c >= 0], minlength=nr*nz)/len(points)
Q = qmc.Sobol(12, seed=3).random(2**17)
def ball(q): U = np.sqrt(1 - (2*q[:, 0] - 1)**2); return (q[:, 2]**(1/3))[:, None]*np.c_[U*np.cos(2*np.pi*q[:, 1]), U*np.sin(2*np.pi*q[:, 1]), 2*q[:, 0] - 1]
b1, b2, b3 = ball(Q[:, 0:3]), ball(Q[:, 3:6]), ball(Q[:, 6:9]); e3 = np.array([0, 0, h])
m0 = mass(2*d*b1); u = mass(e3 + s*b1); om = mass(e3 + s*b1 + Lam*s*b2 + Lam*s*b3)
lu = sla.splu(A); W0 = lu.solve(m0); E = lu.solve(2*(s/d)*(om - u))                                                                       # two poles, each s/d
v = vol.ravel(); de = delta.ravel()
sel = inG & (v > 0)
val = d*W0/v*np.maximum(de, s)**2
print(f"cells {nr*nz}, exit mass of W_0: {1 - (W0 - W0@P*0 - (P.T@W0)).sum() + 0:.4f} (0 means all mass leaves)" if False else f"cells {nr*nz}")
for a, b in ((0, s), (s, L*s), (L*s, d), (d, 2*d)):
    t = sel & (de >= a) & (de < b); print(f"  delta in [{a:4.0f},{b:4.0f}): d W_0 max(delta,s)^2 in [{val[t].min():.2f}, {val[t].max():.2f}]")
D = E/v; neg = sel & (D < 0); print("W_1 = W_0 + c_* E >= 0 in every cell for all c_* <=", f"{(W0[neg]/v[neg]/(-D[neg])).min():.3f}")
