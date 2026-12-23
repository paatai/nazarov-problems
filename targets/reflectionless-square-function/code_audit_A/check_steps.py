# Curated by Paata Ivanisvili
# Small independent checks of single steps.
import numpy as np
from math import pi, sqrt
from fractions import Fraction as Fr
rng = np.random.default_rng(5)
# (1) Section 4.3: the cancellation of S_delta(z) in (4.5).  Finite random measure mu; S_delta(x) = int K_delta(x-y)dmu(y) + const (constants cancel only if they are treated as in the text).
d, s = 3, 1.25; Y = rng.normal(size=(400, d))*3; m = rng.exponential(1, 400); c0 = np.array([.7, -.4, 1.1])
Kd = lambda v, de: v/np.maximum(np.linalg.norm(v, axis=-1), de)[..., None]**(s+1)
S = lambda x, de: (m[:, None]*Kd(x-Y, de)).sum(0)+c0
R = 2.; chi = lambda x: np.clip(2-np.linalg.norm(x, axis=-1)/R, 0, 1)
V = lambda x, de: (m[:, None]*chi(Y)[:, None]*Kd(x-Y, de)).sum(0)-chi(x)*S(x, de)
err = 0
for _ in range(200):
    x, z = rng.normal(size=(2, d)); r = np.linalg.norm(x-z); de = r*rng.uniform(0, 1)
    near = np.linalg.norm(Y-x, axis=1) < 2*r; far = ~near; dx = chi(Y)-chi(x); dz = chi(Y)-chi(z)
    t1 = (m[far, None]*(Kd(x-Y, de)-Kd(z-Y, de))[far]*dx[far, None]).sum(0)
    t2 = (m[near, None]*Kd(x-Y, de)[near]*dx[near, None]).sum(0)-(m[near, None]*Kd(z-Y, de)[near]*dz[near, None]).sum(0)
    t3 = -(chi(z)-chi(x))*((m[near, None]*Kd(z-Y, r)[near]).sum(0)-S(z, r))
    err = max(err, np.abs(V(x, de)-V(z, de)-(t1+t2+t3)).max()/np.abs(S(z, de)).max())
print('(1) V_d(x)-V_d(z) = far + near + (chi(z)-chi(x))[S_rho(z) - int_{near}K_rho dmu]: max relative error %.1e (S_delta(z) has disappeared)' % err)
# (2) Lemma A: signs of the linear terms and P(t)-P(2t) <= 2 int q_t dnu, q_t(x) <= iint k_t dT dT, random measures in R^3 and random planes, c >= 0
chit = lambda v2, t: np.exp(-v2/(4*t))/(4*pi*t); bad = 0; mx = -9
g, w = np.polynomial.legendre.leggauss(80)
for _ in range(60):
    n = 12; X = rng.normal(size=(n, 3)); a = rng.exponential(1, n); t = 10**rng.uniform(-1, .5)
    D2 = ((X[:, None]-X[None])**2).sum(-1); A = chit(D2, t); B = chit(D2, 2*t); Xt = A@a; X2 = B@a
    P1, P2 = (a*Xt**2).sum(), (a*X2**2).sum(); q = A@(a*(Xt))*1.; q = (A*a[None, :])@Xt-Xt*0
    qx = (A*a[None])@Xt-Xt*X2; mx = max(mx, (P1-P2-2*(a*qx).sum())/P1)
    # plane L through 0 spanned by two random directions; T = nu - c H_L; compare q_t(0) (centre x=0) with iint k dT dT
    Q, _r = np.linalg.qr(rng.normal(size=(3, 3))); c = rng.exponential(1); yn = X@Q[:, 2]; yp = X@Q[:, :2]; x2 = (X**2).sum(1)
    q0 = (a[:, None]*a[None]*(chit(x2, t)[:, None]*(A-chit(x2, 2*t)[None]))).sum()
    lin1 = c*(a*chit(x2, t)*(np.exp(-yn**2/(4*t))-1)).sum(); lin2 = c*(a*np.exp(-(yp**2).sum(1)/(8*t))/(8*pi*t)*(np.exp(-yn**2/(4*t))-np.exp(-yn**2/(8*t)))).sum()
    bad += (lin1 > 1e-15)+(lin2 > 1e-15)
print('(2) Lemma A: max of [P(t)-P(2t)-2int q dnu]/P = %.2e (<=0), positive linear terms: %d' % (mx, bad))
# (3) Schur test and the exponents of Section 4.0/6: a_k - k >= 2 lambda, p_1 >= lambda, p_1+p_2 = k/2+2 lambda
ok = True
for k1 in np.linspace(.01, 1.99, 100):
    lam = (2-k1)/8
    for k in np.linspace(1e-6, k1, 50):
        a = 1+k/2-2*lam; p1, p2 = 1-a/2, k-a/2; ok &= a-k >= 2*lam-1e-12 and p1 >= lam-1e-12 and abs(p1+p2-k/2-2*lam) < 1e-12 and 1-p1 >= .25-1e-12 and 1+p2 >= .5-1e-12 and 1+k >= a
print('(3) exponents of the Schur test:', bool(ok))
# (4) Theorem 2: g(kappa) at kappa = 2(k-s), the ranges of s
for k, root in ((2, (1+sqrt(97))/6), (3, (1+sqrt(17))/2), (4, (5+sqrt(217))/6)):
    f = lambda s: 2*k/(3*s+3-2*k)-s/2; print('(4) k=%d: 2k/(3s+3-2k) > s/2 up to s = %.4f ; value there %.1e ; at 3s/... (kappa+2s)/(s+3-kappa) equals it: %s' % (k, root, f(root), all(Fr(2*k-2*x+2*x)/(x+3-2*k+2*x) == Fr(2*k)/(3*x+3-2*k) for x in (Fr(k)-Fr(1, 3), Fr(k)-Fr(1, 7)))))
# (5) Theorem 1: kappa_1 in (s, 2(2-s)), kappa_1 < 2, s+kappa_1 < 3, s+t/2 in [s,2) : for s on a grid of (1,4/3)
print('(5) admissible kappa_1 for s in (1,4/3):', all((s < (k1 := (s+2*(2-s))/2) < 2*(2-s) < 2) and s+k1 < 3 and s+k1/2 < 2 for s in np.linspace(1.0001, 4/3-1e-4, 1000)))
# (6) Lemma 6.2: Phi(r) = r^alpha near 0 violates H_kappa(eps) <= 2 C_0 E(eps) exactly when 0 <= kappa-alpha < const (toy version of Step 1), and 1/(kappa-alpha) is the growth of the ratio
lam = .05
for k in (.1, .7, 1.3):
    a = 1+k/2-2*lam; r = [(1/(k-al))/(1/(1+al)+1/(a-al)) for al in (k-.2 if k > .2 else 0, k-.05, k-.01, k-.001)]; print('(6) kappa=%.1f: H/E for alpha = kappa - (.2,.05,.01,.001): ' % k, ' '.join('%.1f' % x for x in r))
