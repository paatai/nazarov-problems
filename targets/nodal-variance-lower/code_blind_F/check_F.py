# Sanity checks for blind_reconstruction_F.md and blind_reconstruction_G.md (illustration only).
import numpy as np
from scipy.ndimage import label
rng = np.random.default_rng(5)
phi = lambda t: np.exp(-t*t/2)/np.sqrt(2*np.pi)

# 1. The operator inequalities (3.3) for random data, also with strongly dependent directions
def algebra(D, nJ, nU, lam, common):
    def unit(m):
        V = rng.normal(size=(D, m))+common*np.sqrt(D)*rng.normal(size=(D, 1))
        return V/np.linalg.norm(V, axis=0)
    V, X = unit(nJ), unit(nU); w = rng.exponential(size=nU)*nJ/nU
    C = V@V.T; A = (X*w)@X.T; Di = np.linalg.inv(np.eye(D)+C+lam*A); B = Di@C@Di
    ev = np.linalg.eigvalsh(B); G = V.T@V
    e = (G**2).sum(1)-1+lam*((V.T@X)**2@w)
    return dict(minB=ev[0].round(9), maxB=ev[-1].round(4), HS2_over_J=((B*B).sum()/nJ).round(4), lam_trBAB_over_J=(lam*np.trace(B@A@B)/nJ).round(4),
                mean_Bvv=np.einsum('ip,ij,jp->p', V, B, V).mean().round(4), mean_lower_bound=((2+e)**-2.0).mean().round(4), mean_e=e.mean().round(3))
for par in ((400, 40, 200, 20, 0), (400, 40, 200, 20, .3), (120, 40, 200, 50, 0), (60, 50, 100, 5, .1)):
    print('D,|J|,|U|,lambda,common =', par, {k: float(v) for k, v in algebra(*par).items()})

# 2. Main term: P(top of h+alpha g_u > 0) for h = -alpha*theta-|x|^2, d = 2: derivative in the variance of g(p)
for al in (.2, .1, .05):
    th = .75; b = np.linspace(-9, 9, 361); bx, by = np.meshgrid(b, b); W = phi(bx)*phi(by)*(b[1]-b[0])**2
    thr = th-al*(bx**2+by**2)/4
    dP = (W*thr*phi(thr)).sum()
    print(f'alpha={al}: derivative of the crossing probability {dP:.4f}, leading term theta*phi(theta) = {th*phi(th):.4f}')

# 3. Volume order of the variance for a spectral density 1_E, E = product of symmetric fat Cantor sets (no interior point in the limit)
def fat_cantor(x, depth=7):
    a, b = np.zeros_like(x), np.ones_like(x); ok = (x >= 0) & (x <= 1); r = 1.0
    for n in range(1, depth+1):
        gap = 4.0**-n; r2 = (r-gap)/2; y = x-a
        left = y <= r2; right = y >= r-r2
        ok &= left | right; a = np.where(right, a+r-r2, a); r = r2
    return ok
n = 512; dx = .5; k = 2*np.pi*np.fft.fftfreq(n, dx); M0 = 2.0
E1 = fat_cantor(np.abs(k)/M0); E = E1[:, None] & E1[None, :]
print('fraction of [-M0,M0]^2 in E:', round(E.sum()/((np.abs(k) <= M0).sum()**2), 3), '; lattice frequencies in E:', int(E.sum()))
g = (np.arange(n)-n/2)*dx; X, Y = np.meshgrid(g, g, indexing='ij'); Rad = np.hypot(X, Y)
Rs = (15, 30, 60, 120)
def counts(f, lev):
    la, ma = label(f >= lev); lb, mb = label(f < lev); out = []
    for R in Rs:
        o = Rad >= R
        es = ma-len(np.setdiff1d(np.unique(la[o]), [0])); out.append((es, es+mb-len(np.setdiff1d(np.unique(lb[o]), [0]))))
    return out
res = {0.: [], 1.: [], 2.: []}
for t in range(150):
    z = np.fft.fft2(rng.normal(size=(n, n)))*E; f = np.fft.ifft2(z).real; f /= np.sqrt(E.sum())/n
    for lev in res: res[lev].append(counts(f, lev))
for lev, v in res.items():
    v = np.array(v)
    for i, R in enumerate(Rs):
        print(f'level {lev} R={R}: Var N_ES/R^2 = {v[:, i, 0].var(ddof=1)/R**2:.5f}, Var N_LS/R^2 = {v[:, i, 1].var(ddof=1)/R**2:.5f}, mean N_LS/R^2 = {v[:, i, 1].mean()/R**2:.4f}')
