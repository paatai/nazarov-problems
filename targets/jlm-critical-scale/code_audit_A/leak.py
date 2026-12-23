# The boundary term of Lemma 3 for the line: Sigma = C, Sigma' = {0 < Re y < L}, gamma' = [0,L].  On the real axis the splitting is explicit:
#   E F^_S(x) conj F^_S(y) = e^{-(x-y)^2/2} h_S((x+y)/2),   h_S(c) = (erf(b-c)-erf(a-c))/2 for S = {a < Re < b}   (checked below by quadrature over C).
# D = (1/2 pi)(Delta arg F - Delta arg F_{Sigma'}).  Tilted means E_lambda[D] (weight e^{lambda D}) by a reversible chain, log E e^{lambda D} by integration.
import numpy as np, sys
from scipy.special import erf
from scipy.integrate import dblquad
rng = np.random.default_rng(7)
def cov(x, a, b): c = (x[:, None]+x[None, :])/2; return np.exp(-(x[:, None]-x[None, :])**2/2)*(erf(b-c)-erf(a-c))/2
def check(x, y, a, b):
    K = lambda z, w: np.exp(z*np.conj(w)-abs(z)**2/2-abs(w)**2/2)
    f = lambda v, u: (K(x, u+1j*v)*np.conj(K(y, u+1j*v))).real/np.pi
    return dblquad(f, a, b, -8, 8)[0]
print("covariance check:", [(round(check(x, y, 0, 2.5), 8), round(cov(np.array([x, y]), 0, 2.5)[0, 1], 8)) for x, y in ((0, .3), (1, 1.7), (2.4, 2.0))])
def root(C): w, V = np.linalg.eigh(C); k = w > 1e-13; return (V[:, k]*np.sqrt(w[k])).T
def run(L, lams, n=400, steps=700, dx=1/15):
    x = np.arange(0, L+dx/2, dx); A = root(cov(x, 0, L)); B1 = root(cov(x, -40, 0)); B2 = root(cov(x, L, L+40)); R = np.vstack([A, B1, B2]); na = len(A); d = len(R)
    g = lambda s: (rng.standard_normal(s)+1j*rng.standard_normal(s))/np.sqrt(2)
    def D(z):
        X = z[:, :na]@A; F = X+z[:, na:]@R[na:]
        w = lambda Y: np.angle(Y[:, 1:]*Y[:, :-1].conj()).sum(1)/(2*np.pi)
        return w(F)-w(X)
    z = g((n, d)); v = D(z); out = []
    m0 = np.concatenate([D(g((4000, d))) for _ in range(10)]); print("L=%g: %d modes; untilted, 40000 samples: var D = %.4f, P(|D|>1/2)=%.4f, P(|D|>1)=%.1e, max|D|=%.2f" % (L, d, m0.var(), np.mean(abs(m0) > .5), np.mean(abs(m0) > 1), abs(m0).max()), flush=True)
    prev, F, lp = 0.0, 0.0, 0.0
    for lam in lams:
        s = np.zeros(2)
        for t in range(steps):
            be = (0.9, .5, .25, .1)[t % 4]; z1 = np.sqrt(1-be*be)*z+be*g((n, d)); v1 = D(z1); a = np.log(rng.random(n)) < lam*(v1-v); z[a] = z1[a]; v[a] = v1[a]
            if t >= steps//3: s += (v.mean(), 1)
        m = s[0]/s[1]; F += (lam-lp)*(m+prev)/2; prev, lp = m, lam; out.append((lam, m, F)); print("   lambda=%5.1f  E_lambda[D]=%.4f  log E e^{lambda D} = %.3f   (divided by lambda^2: %.4f)" % (lam, m, F, F/lam**2), flush=True)
    return out
for L, lams in ((8, (1, 2, 4, 6, 9, 13, 18, 25)), (16, (1, 2, 4, 6, 9, 13, 18, 25)), (32, (2, 6))): run(L, lams)
