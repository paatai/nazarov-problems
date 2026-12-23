# Sanity checks for blind_reconstruction_D.md (illustration only, the proofs do not use them).
import numpy as np
from scipy.special import jv
rng = np.random.default_rng(7)

# 1. Lemma 5 for a = 1, b = cos 2 theta: size of the error field and of the relative covariance.
def fourier_matrix(vals, K):
    n = len(vals); c = np.fft.fft(vals)/n
    idx = np.arange(-K, K+1)
    return c[(idx[:, None]-idx[None, :]) % n]
for R in (5, 10, 20):
    eps = R**-0.5*0.5
    n = 4096; th = 2*np.pi*np.arange(n)/n
    beta = np.sqrt(1+eps*np.cos(2*th))-1
    for fac in (1.5, 2, 3):
        K = int(fac*(R+1)); big = 6*(R+1)
        M = fourier_matrix(beta, big); idx = np.arange(-big, big+1); low = abs(idx) <= K
        B = np.where(low[:, None] & low[None, :], M, 0); E = M-B
        err = max(np.linalg.norm(E@(jv(idx, r)*(-1j)**idx)) for r in np.linspace(0, R, 41))
        Bl = M[np.ix_(low, low)]; S = 2*Bl+Bl@Bl; s = np.linalg.eigvalsh((S+S.conj().T)/2)
        chi = np.prod((1-s**2)**-0.5)
        print(f'R={R} eps={eps:.3f} K={K}: sup sd(F_(1+eps b)-F~ on D_R) = {err:.1e}, ||S||_HS^2 = {(s**2).sum():.3f}, R eps^2 = {R*eps**2:.3f}, E Lambda^2 = {chi:.3f}')

# 2. Theorem D (i): the bound for nu(a_n), a_n = exp(n cos 2 theta)
th = np.linspace(0, 2*np.pi, 200001)[:-1]
for n in (0, 2, 10, 50, 250):
    a = np.exp(n*(np.cos(2*th)-1)); a /= a.mean()
    c, s = np.cos(th), np.sin(th)
    print(f'n={n}: nu(a_n) <= {np.sqrt((s*s*a).mean()*(c**4*a).mean()/(c*c*a).mean())/(4*np.pi):.5f}')

# 3. Lemma 2 for the same-noise coupling: mean number of nodal curves for nearby densities (plane waves, Monte Carlo)
from scipy.ndimage import label
def field(coef, X, Y, k):
    return (np.exp(1j*(np.multiply.outer(X, k[:, 0])+np.multiply.outer(Y, k[:, 1])))@coef).real
def count(f, inside):
    tot = 0
    for sg in (1, -1):
        lab, m = label(sg*f > 0)
        bad = np.unique(lab[~inside]); tot += m-len(np.setdiff1d(bad, [0]))
    return tot
R = 20; g = np.linspace(-R-1, R+1, 281); X, Y = np.meshgrid(g, g, indexing='ij'); inside = X**2+Y**2 < R*R
J = 128; t = np.pi*(np.arange(J)+.5)/J; k = np.c_[np.cos(t), np.sin(t)]
P = np.exp(1j*(X.ravel()[:, None]*k[:, 0]+Y.ravel()[:, None]*k[:, 1]))
res = {e: [] for e in (0, .05, .1, .2)}; mean = {e: [] for e in res}
for _ in range(150):
    z = (rng.normal(size=J)+1j*rng.normal(size=J))/np.sqrt(J)
    base = None
    for e in res:
        f = (P@(np.sqrt(1+e*np.cos(2*t))*z)).real.reshape(X.shape); N = count(f, inside)
        if e == 0: base = N
        res[e].append(abs(N-base)); mean[e].append(N)
for e in res: print(f'eps={e}: E N = {np.mean(mean[e]):.2f}, E|N_eps-N_0| = {np.mean(res[e]):.2f}, ratio to eps R^2 = {np.mean(res[e])/max(e,1e-9)/R**2 if e else 0:.4f}')

# 4. chi^2 formula for one coordinate
for s in (0.3, -0.4):
    x = np.linspace(-12, 12, 400001); d = x[1]-x[0]
    p = np.exp(-x*x/2)/np.sqrt(2*np.pi); qd = np.exp(-x*x/2/(1+s))/np.sqrt(2*np.pi*(1+s))
    print(f'sigma={s}: E Lambda^2 = {(qd*qd/p).sum()*d:.6f}, formula {(1-s*s)**-0.5:.6f}')
