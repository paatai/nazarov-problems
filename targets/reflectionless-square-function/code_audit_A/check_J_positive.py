# Curated by Paata Ivanisvili
# Theorem 4 (a),(c), end-to-end and non-radial: J_kappa(rho) = int R^s rho . R^{s'} rho d rho for mixtures of Gaussians in R^3 (fields by 1F1, integral by Gauss-Hermite).
# Printed: the smallest value of J divided by the natural size  int |R^s rho||R^{s'} rho| d rho, over random mixtures, and after a local search that tries to make J negative.
import numpy as np
from math import gamma
from scipy.special import hyp1f1
rng = np.random.default_rng(11); d = 3
class F:                                   # field K_s * G, G = standard Gaussian of width a:  c a^{-s} (x/a) f(|x|^2/(2a^2))
    def __init__(self, s):
        z = np.concatenate([np.linspace(0, 4, 400), np.linspace(4, 60, 1200)[1:]]); self.z = z; self.s = s
        # |.|^{1-s} * G = 2^{(1-s)/2} Gamma((d+1-s)/2)/Gamma(d/2) 1F1((s-1)/2; d/2; -|x|^2/2);   K_s*G = grad/(1-s)
        self.c = 2**((1-s)/2)*gamma((d+1-s)/2)/gamma(d/2)*((s-1)/2)/(d/2)/(s-1)
        self.f = hyp1f1((s+1)/2, d/2+1, -z)
        self.tail = self.f[-1]*z[-1]**((s+1)/2)
    def __call__(self, X, a):              # X: (...,3)
        z = (X**2).sum(-1)/(2*a*a); f = np.where(z < self.z[-1], np.interp(z, self.z, self.f), self.tail*np.maximum(z, 1)**(-(self.s+1)/2))
        return self.c*a**(-self.s-1)*f[..., None]*X
gh, gw = np.polynomial.hermite_e.hermegauss(14); gw = gw/gw.sum()
N3 = np.array(np.meshgrid(gh, gh, gh, indexing='ij')).reshape(3, -1).T; W3 = np.einsum('i,j,k->ijk', gw, gw, gw).ravel()
keep = W3 > 1e-9; N3, W3 = N3[keep], W3[keep]
def J(par, Fs, Fs1):
    m, c, a = par; num = den = 0.
    for i in range(len(m)):
        X = c[i]+a[i]*N3; U = sum(m[j]*Fs(X-c[j], a[j]) for j in range(len(m))); V = sum(m[j]*Fs1(X-c[j], a[j]) for j in range(len(m)))
        dot = (U*V).sum(-1); num += m[i]*(W3*dot).sum(); den += m[i]*(W3*np.sqrt((U**2).sum(-1)*(V**2).sum(-1))).sum()
    return num/den
# check of the field formula: at large |x| the field is x/|x|^{s+1}
for s in (1.2, 2.5): x = np.array([[7., 0, 0]]); print('field test s=%.1f: %.5f (limit %.5f times 1+O(1/49))' % (s, F(s)(x, 1.)[0, 0], 7.**(-s)))
for s, ka in [(1.05, 1.0), (1.2, 1.4), (1.33, 1.34), (1.5, 1.3), (2.0, .8)]:
    Fs, Fs1 = F(s), F(s+ka); best = 9; bp = None
    for t in range(250):
        k = rng.integers(2, 6); par = (rng.exponential(1, k), rng.normal(size=(k, 3))*rng.uniform(.3, 3), 10**rng.uniform(-.6, .3, k)); v = J(par, Fs, Fs1)
        if v < best: best, bp = v, par
    first = best; st = .3
    for t in range(600):
        par = (bp[0]*np.exp(st*rng.normal(size=len(bp[0]))), bp[1]+st*rng.normal(size=bp[1].shape), bp[2]*np.exp(.5*st*rng.normal(size=len(bp[0]))))
        if par[2].max()/par[2].min() > 8: continue
        v = J(par, Fs, Fs1)
        if v < best: best, bp = v, par
        else: st = max(st*.995, .03)
    print('s=%.2f kappa=%.2f: min J/size over 250 random mixtures %.4f, after local search %.4f' % (s, ka, first, best))
