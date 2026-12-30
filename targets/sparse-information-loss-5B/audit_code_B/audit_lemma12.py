# Curated by Paata Ivanisvili
# Numerical test of Lemma 12 for the field of Lemma 14 (i=1, m=2), at positive heights eps < h:
#   int log|Phi(x,eps)| dx  >=  int log|Phi(x,h)| dx - pi (h-eps)  >=  int log s(x,h) dx - pi (h-eps),
# Phi = s + i (V+v0), nu = random sum of point masses, v0 and the interval arbitrary.
import numpy as np
from audit_c13 import b, c
from flint import arb
N = 230; L = [1, 2, 5, 13, 37]
C = np.zeros((5, N+1))
for j in range(1, 5): C[j, 1:] = [float(arb(c(n, j)).mid()) for n in range(1, N+1)]
A = np.zeros((5, N+1)); A[0] = np.array([float(b[n].mid()) for n in range(N+1)])+C[1:].sum(0); A[1:] = -C[1:]
def field(x, t, z, m):
    """s and V at the points x (array), height t (scalar or array of the same shape)"""
    a = x[:, None]-z[None, :]; P = a[:, :, None]; Q = a[:, None, :]; T = np.broadcast_to(np.asarray(t, float).reshape(-1, 1, 1), (len(x), 1, 1))
    mm = m[:, None]*m[None, :]; r2 = P*P+Q*Q; s = 0; V = 0
    for j in range(5):
        top = N if j < 2 else 24; d0 = r2+L[j]*T*T; x1 = 2*P*Q/d0; x2 = L[j]*T*T/d0
        g = [np.ones_like(d0)]; g.append(1.5*x1)
        for n in range(2, top+1): g.append(((n+.5)*x1*g[-1]+(n+1)*x2*g[-2])/n)
        S1 = 0; S2 = 0
        for n in range(top+1):
            S1 = S1+A[j, n]*(g[n]-(g[n-2] if n > 1 else 0)); S2 = S2+A[j, n]*(g[n]-(g[n-1] if n > 0 else 0))
        f = d0**-1.5; s = s+S1*L[j]*T*f; V = V+S2*(P+Q)*f
    k = 1/(2*np.sqrt(np.pi)); return (k*s*mm).sum((1, 2)), (k*V*mm).sum((1, 2))
gx, gw = np.polynomial.legendre.leggauss(12)
def integ(F, lo, hi, cells):
    e = np.linspace(lo, hi, cells+1); mid = (e[:-1]+e[1:])/2; h = (hi-lo)/cells/2
    X = (mid[:, None]+h*gx).ravel(); return (F(X).reshape(-1, 12)*gw).sum()*h
rng = np.random.default_rng(3); w1 = w2 = 1e9; ad = 0; pos = 1e9
for trial in range(400):
    k = rng.integers(1, 7); z = rng.uniform(-1, 1, k); m = 10**rng.uniform(-2, 1, k)
    lo = rng.uniform(-1.5, 1); hi = lo+10**rng.uniform(-1.3, 0.3); h = 10**rng.uniform(-1.3, 0.3); eps = h*10**rng.uniform(-1.5, -.1)
    s0, V0 = field(np.array([(lo+hi)/2]), eps, z, m); v0 = float(rng.choice([0, -V0[0], -V0[0]*rng.uniform(0, 2), rng.normal()*s0[0]*5]))
    cells = int(np.ceil((hi-lo)/eps))+4
    def lg(t): return lambda X: (lambda sv: .5*np.log(sv[0]**2+(sv[1]+v0)**2))(field(X, t, z, m))
    Ie = integ(lg(eps), lo, hi, cells); Ih = integ(lg(h), lo, hi, cells); Is = integ(lambda X: np.log(field(X, h, z, m)[0]), lo, hi, cells)
    w1 = min(w1, Ie-Ih+np.pi*(h-eps)); w2 = min(w2, Ie-Is+np.pi*(h-eps))
    # exact balance: Ie = Ih + int (arg Phi(x_+)-arg Phi(x_-)) dt + 2 int int D s/|Phi|^2, so the rest must be >= 0
    cv = 400; e = np.geomspace(eps, h, 41); G = 0
    for a_, b_ in zip(e[:-1], e[1:]):
        t = (a_+b_)/2+(b_-a_)/2*gx; hv = (b_-a_)/2
        for X0, sg in ((hi, 1), (lo, -1)):
            s, V = field(np.full(12, X0), t, z, m); G += sg*(np.arctan2(V+v0, s)*gw).sum()*hv; pos = min(pos, s.min())
    ad = min(ad, Ie-Ih-G)
print("400 random cases: min of [left - right] for |Phi(.,h)|: %.4g; for s(.,h): %.4g (both must be >= 0)" % (w1, w2))
print("min of 2 int int D s/|Phi|^2 computed from the balance: %.3g (must be >= 0 up to quadrature error); min s: %.3g > 0" % (ad, pos))
