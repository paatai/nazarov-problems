# Curated by Paata Ivanisvili
# Monte Carlo test of B_a(nu) >= c_0 N_a(nu) and of the cut-off identity in Proposition B.8.
# nu: random Gaussian mixtures and clusters around thin circles, away from the centre 0 (positive measures); kernels evaluated on pairs i != j.
import numpy as np
from scipy.special import loggamma
rng = np.random.default_rng(7)
def R(l, xi, d, s, a):
    tau = (s-1)/2; b = a/2; L = loggamma
    f = lambda z: L((l+tau+1j*z)/2)+L((l+tau-1j*z)/2)-L((l+d-tau+1j*z)/2)-L((l+d-tau-1j*z)/2)
    return ((tau-b+1j*xi)*np.exp(f(xi+1j*b)-f(xi+0j))).real/tau
xi = np.concatenate([np.linspace(0, 60, 3001), np.geomspace(60, 4000, 300)])
def c0(d, s, a): return min(R(l, xi, d, s, a).min() for l in range(0, 200))
def pairs(X, Y): return ((X[:, None, :]-Y[None, :, :])**2).sum(-1)
def forms(X, w, s, a):
    r = np.sqrt((X**2).sum(1)); P = X*r[:, None]**(-a)
    D2 = pairs(X, X); np.fill_diagonal(D2, np.inf)
    num = (P*X).sum(1)[:, None]+(P*X).sum(1)[None, :]-P@X.T-X@P.T
    W = w[:, None]*w[None, :]
    return (W*num*D2**(-(s+1)/2)).sum(), (W*r[:, None]**(-a/2)*r[None, :]**(-a/2)*D2**((1-s)/2)).sum()
for (d, s, a) in [(3, 1.6, 0.55), (4, 2.4, 1.3), (8, 5.5, 3.9), (10, 6.5, 5.4)]:
    c = c0(d, s, a); rat = []
    for trial in range(12):
        K = rng.integers(1, 6); M = 2500
        cen = rng.normal(size=(K, d)); cen *= (rng.uniform(1, 6, K)/np.linalg.norm(cen, axis=1))[:, None]
        lab = rng.integers(0, K, M)
        if trial % 3 == 2:      # shells |x| ~ const with tangential concentration
            X = rng.normal(size=(M, d)); X[:, 2:] *= 0.15; X /= np.linalg.norm(X, axis=1)[:, None]; X *= rng.uniform(0.95, 1.05, M)[:, None]*rng.choice([1., 3.], M)[:, None]
        else:
            X = cen[lab]+rng.normal(size=(M, d))*0.25
        w = rng.uniform(0.2, 2, K)[lab]
        ok = np.linalg.norm(X, axis=1) > 0.2; X = X[ok]; w = w[ok]
        B, N = forms(X, w, s, a); rat.append(B/N)
    print("d,s,a=%s  c_0=%.4f   min and max of B_a/N_a over samples: %.4f %.4f"%((d, s, a), c, min(rat), max(rat)))
# algebraic identity: (chi^2 phi)(x)-(chi^2 phi)(y) = chi chi'(phi-phi') + (chi-chi')(chi phi+chi' phi')
x, y = rng.normal(size=(2, 5)); u, v = rng.uniform(size=2); p, q = x*np.linalg.norm(x)**-1.3, y*np.linalg.norm(y)**-1.3
print("identity residual", np.abs(u*u*p-v*v*q-(u*v*(p-q)+(u-v)*(u*p+v*q))).max())
