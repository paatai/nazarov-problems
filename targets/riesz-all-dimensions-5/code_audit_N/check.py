# Curated by Paata Ivanisvili
# (1) Example against "weak limits of reflectionless measures with bounded local energies and TAILS are reflectionless": parallel m-planes at the heights
#     2kR +- h/2 (density 1) and (2k+1)R (density rho), k in Z. Normal field of a plane of density p at height difference t: p sgn(t)|t|^{m-s} (constant factor omitted).
# (2) Lemma 2(a) for random clustered point measures (pairs x != y), d = 2, s = 1.5.
import numpy as np
from scipy.optimize import brentq
from scipy.special import zeta
def pair(c, R, al):                                    # sum over k>=1 of (kR-c)^{-al}-(kR+c)^{-al}, al in (0,1): direct sum plus Euler-Maclaurin tail
    k = np.arange(1, 20001); s0 = ((k*R-c)**-al-(k*R+c)**-al).sum(); return s0+2*al*c*R**(-al-1)*zeta(al+1, 20001)
for d_, m, s in ((2, 1, 1.5), (4, 2, 2.3)):
    al = s-m
    for R in (10., 1e2, 1e3, 1e4):
        rho = R**(al+1)
        odd = lambda x: pair(x, R, al)-pair(x, 2*R, al)                  # images at the odd multiples of R
        F = lambda h: h**-al - rho*odd(h/2) - (pair(0., 2*R, al)+pair(h, 2*R, al)) if h else np.inf    # field at height +h/2: partner, heavy planes, other light planes (2kR-h/2, 2kR+h/2)
        h = brentq(F, 1e-3, R/3); tail = sum(2*rho*((2*k+1)*R)**(-al-1) for k in range(20000))
        print(f'm={m}, s={s}, R={R:7.0f}: rho={rho:10.3g}, h={h:.5f}, field at +h/2: {F(h):.1e}, tail int|y|^(-s-1) (up to a constant) = {tail:.3f}, field of the limit (two planes) = +-{h**-al:.4f}')
rng = np.random.default_rng(2); s = 1.5; worst = 0
for trial in range(40):
    cen = rng.uniform(-.8, .8, (12, 2)); P = np.concatenate([c+rng.normal(size=(120, 2))*10**rng.uniform(-3, -.7) for c in cen]); w = rng.random(len(P))**3/len(P)
    phi = np.maximum(0, 1-np.hypot(*P.T)); Z = P[:, None]-P[None]; r = np.hypot(Z[..., 0], Z[..., 1]); np.fill_diagonal(r, np.inf); near = r <= 1
    U = lambda q: ((r <= q)*r**(1-s)) @ w; G = -((near*r**(-s-1))[..., None]*Z*w[None, :, None]).sum(1)            # (n1): 1/2 sum K.(X-X') = - int G.X
    J = (near*(phi[:, None]-phi[None])**2*r**(-s-1)) @ w; U1 = U(1.); ee = {j: phi**2*(U(2.**(j+1))-U(2.**j)) for j in range(-14, 0)}
    k = int(rng.integers(-8, -3)); K = 1; N = 2; x0 = P[rng.integers(len(P))]; R = 2.**k*4*N; q = np.hypot(*(P-x0).T)
    E = sum(2.**(j-k)*ee[j] for j in ee if j < k-K)+sum(ee[j] for j in range(k-K, k))+sum(2.**(k-j)*ee[j] for j in range(k, 0))+2.**k*(phi**2*(1+U1+np.hypot(*G.T))+J); EB = (E*w)[q <= 2*R].sum()
    A = rng.normal(size=(2, 2)); b = rng.normal(size=2); t = (P-x0)/R; c = np.maximum(0, 1-(t**2).sum(1)); dc = -6*c[:, None]**2*t/R*(c > 0)[:, None]
    lin = (P-x0) @ A.T+b*R; X = lin*c[:, None]**3; DX = np.einsum('ni,nl->nil', dc, lin)+c[:, None, None]**3*A.T[None]          # DX[i,l] = d_i X_l
    nrm = max(np.abs(X).max()/2.**k, np.abs(DX).sum((1, 2)).max(), 60*(abs(A).sum()+abs(b).sum())/R*2.**k); X, DX = X/nrm, DX/nrm
    M = (r <= 2.**(k-K))*r**(-s-1); T = np.einsum('nm,nmi,nml,m->nil', M, Z, Z, w)*(phi**2)[:, None, None]; val = abs((DX*T*w[:, None, None]).sum()); worst = max(worst, val/EB)
print('Lemma 2(a): largest |int DX:dT_k| / E_k(B\') in 40 random cases:', round(worst, 4))
