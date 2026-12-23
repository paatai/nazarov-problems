# Curated by Paata Ivanisvili
# Audit E, checks of Lemmas 3.1(c), 6.1, 6.2 with own code.
#  (A) smallest determinant of Cov(f(x),grad f(x),f(y),grad f(y)) for |x-y|=r>=1 (plane wave).
#  (B) Lemma 6.2 for hostile point sets and signs: lattices at distances where J0^2 is large, k larger than the
#      effective dimension (then Gamma is singular and the projection P matters), signs taken from eigenvectors.
#  (C) Lemma 6.1: exact log E L^2 = -1/2 sum log(1-sigma_i^2) against 5 tau^2 |G|_HS^2.
import numpy as np
from scipy.special import j0, j1, jv, eval_legendre
rng = np.random.default_rng(11)

# ---------------- (A)
def Sigma(r):
    # K(x,y)=J0(|x-y|), x=0, y=(r,0). Order: f(x), f1(x), f2(x), f(y), f1(y), f2(y)
    J0, J1, J2 = j0(r), j1(r), jv(2, r)
    S = np.zeros((6, 6)); S[:3, :3] = S[3:, 3:] = np.diag([1, .5, .5])
    K_r = -J1; K_rr = -(J0 - J2) / 2; K_t = -J1 / r            # radial derivatives of J0(|h|) at h=(r,0)
    B = np.zeros((3, 3))                                       # E [f,f1,f2](x) [f,f1,f2](y)
    B[0, 0] = J0; B[0, 1] = K_r; B[1, 0] = -K_r                # d/dy1 K = K_r ; d/dx1 K = -K_r
    B[1, 1] = -K_rr; B[2, 2] = -K_t
    S[:3, 3:] = B; S[3:, :3] = B.T
    return S
# independent test of Sigma by averaging over the unit circle
t = 2 * np.pi * np.arange(4096) / 4096; c, s = np.cos(t), np.sin(t)
for r in (1.0, 2.7, 9.0):
    V = np.array([np.ones_like(t) + 0j, 1j * c, 1j * s, np.exp(1j * r * c), 1j * c * np.exp(1j * r * c), 1j * s * np.exp(1j * r * c)])
    assert np.abs((V @ V.conj().T / 4096).real - Sigma(r)).max() < 1e-12
rs = np.r_[np.linspace(1, 12, 1101), np.linspace(12, 400, 4000)]
d = np.array([np.linalg.det(Sigma(r)) for r in rs]); lam = np.array([np.linalg.eigvalsh(Sigma(r))[0] for r in rs])
print(f'(A) min det Sigma(r), r>=1: {d.min():.3e} at r={rs[d.argmin()]:.2f}; min eigenvalue {lam.min():.2e} at r={rs[lam.argmin()]:.2f}; limit 1/16={1/16}; min det for r>=8.5: {d[rs>=8.5].min():.4f}')

# ---------------- (B), (C)
def lemma(Gam, Kx, dsg, tau):
    k = len(Gam); ev, U = np.linalg.eigh(Gam); keep = (ev >= .5) & (ev <= 1.5)
    P = U[:, keep] @ U[:, keep].T; Gi = U[:, keep] / ev[keep] @ U[:, keep].T
    D = np.diag(dsg); T = P @ D @ P; A = Gi @ T                 # G = ev* A ev
    M = A.T @ Gam @ A @ Gam                                      # non-zero spectrum of G*G
    hs2 = np.trace(M); op = np.sqrt(np.abs(np.linalg.eigvals(M)).max())
    E = ((Gam - np.eye(k))**2).sum()
    C1 = (np.eye(k) + tau * T) @ Gam @ (np.eye(k) + tau * T)     # covariance of f2' on I
    e1 = np.diag(T @ Gam) - dsg; e2 = np.diag(T @ Gam @ T)
    err = np.abs(np.diag(C1) - (1 + 2 * tau * (dsg + e1) + tau**2 * e2)).max()
    # E|(G f2)(x)|^2 = |G* k_x|^2 with G* = ev* A^T ev, K_x = ev k_x
    y = A.T @ Kx; var = np.einsum('ij,ij->j', y, Gam @ y); rat = (var / (6 * (Kx**2).sum(0))).max()
    B = tau * (A + A.T) + tau**2 * A @ Gam @ A.T                 # S = ev* B ev
    sig = np.linalg.eigvals(B @ Gam).real
    logL2 = -.5 * np.log(1 - sig**2).sum()
    return dict(k=k, rankP=int(keep.sum()), op=op, hs=hs2 / (3 * k), var=rat, emax=np.abs(e1).max(), e2=(e2.min(), e2.max()),
                sume=np.abs(e1).sum() / (5 * np.sqrt(k * E)), Eoff=E, err=err, chi=logL2 / (5 * tau**2 * hs2), smax=np.abs(sig).max())
def show(name, r):
    print(f"{name:44s} k={r['k']:4d} rk P={r['rankP']:4d} |G|op={r['op']:.3f}(<=1.732) |G|HS^2/3k={r['hs']:.3f} var/bound={r['var']:.3f} max|e|={r['emax']:.2f} e' in [{r['e2'][0]:.2f},{r['e2'][1]:.2f}] sum|e|/bound={r['sume']:.3f} E_offdiag={r['Eoff']:.1f} logEL2/bound={r['chi']:.3f} err={r['err']:.0e}")

def lattice(R, a, jitter=0.0):
    g = np.arange(-int(R / a) - 2, int(R / a) + 3); i, j = np.meshgrid(g, g)
    p = np.c_[(i + .5 * j).ravel() * a, (np.sqrt(3) / 2 * j).ravel() * a]; p = p + jitter * rng.normal(size=p.shape)
    return p[np.hypot(*p.T) < R]
def randomset(R, k, sep=9.0):
    out = []
    while len(out) < k:
        q = R * np.sqrt(rng.random()) * np.exp(2j * np.pi * rng.random())
        if all(abs(q - o) >= sep for o in out): out.append(q)
    return np.c_[np.real(out), np.imag(out)]
def runP(name, p, R):
    D = np.hypot(p[:, None, 0] - p[None, :, 0], p[:, None, 1] - p[None, :, 1]); Gam = j0(D)
    x = np.r_[rng.uniform(-R, R, (150, 2)), p[rng.integers(0, len(p), 100)] + rng.normal(size=(100, 2)) * 5]
    Kx = j0(np.hypot(p[:, None, 0] - x[None, :, 0], p[:, None, 1] - x[None, :, 1]))
    k = len(p); tau = min(.1, 1 / np.sqrt(k)); w, U = np.linalg.eigh(Gam)
    for sn, ds in (('random signs', rng.choice([-1., 1.], k)), ('all +', np.ones(k)), ('signs of top eigenvector', np.where(U[:, -1] >= 0, 1., -1.)),
                   ('signs of eigenvector near 1', np.where(U[:, np.abs(w - 1).argmin()] >= 0, 1., -1.))):
        show(f'{name}; {sn}', lemma(Gam, Kx, ds, tau))
print('(B) plane wave')
runP('random, R=60', randomset(60, 40), 60)
runP('lattice a=10.17, R=60', lattice(60, 10.1735), 60)
runP('lattice a=9, R=110 (k>2R)', lattice(110, 9.0), 110)
runP('lattice a=9 jitter .5, R=110', lattice(110, 9.6, .3), 110)
print('(B) sphere, P_n')
for n, k in ((60, 60), (60, 160)):
    nu = np.sqrt(n * (n + 1)); pts = np.zeros((0, 3))
    while len(pts) < k:
        q = rng.normal(size=3); q /= np.linalg.norm(q)
        if len(pts) == 0 or np.arccos(np.abs(pts @ q).clip(0, 1)).min() * nu >= 9: pts = np.r_[pts, q[None]]
    Gam = eval_legendre(n, (pts @ pts.T).clip(-1, 1)); np.fill_diagonal(Gam, 1.0)
    x = rng.normal(size=(200, 3)); x /= np.linalg.norm(x, axis=1)[:, None]; Kx = eval_legendre(n, (pts @ x.T).clip(-1, 1))
    for sn, ds in (('random signs', rng.choice([-1., 1.], k)), ('all +', np.ones(k))): show(f'n={n}; {sn}', lemma(Gam, Kx, ds, min(.1, 1 / np.sqrt(k))))
