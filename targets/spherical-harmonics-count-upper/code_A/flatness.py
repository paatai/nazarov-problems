# Curated by Paata Ivanisvili
# Sanity check of Theorem 5: H^1(Z(f)) <= (2 pi/t) ( (1/2) log P_n(cosh 2t) + kappa(f) ),  kappa(f) = log ||f||_2 - mean log|f|
# (normalized measure on the sphere).  Also the limit function Theta(K) = min_tau (log I_0(2 tau) + 2K)/(2 tau).
import numpy as np
from scipy.special import lpmv, gammaln, ive
from math import pi, log, sqrt
rng = np.random.default_rng(7)
def logP(n, x):                       # log P_n(x), x >= 1
    a, b, s = 1.0, x, 0.0
    if n == 0: return 0.0
    for k in range(1, n):
        a, b = b, ((2*k + 1)*x*b - k*a)/(k + 1)
        if b > 1e100: a /= 1e100; b /= 1e100; s += 100*log(10)
    return log(b) + s
def basis(n, X):                      # columns: orthonormal harmonics (normalized measure) at the points X (3 x N)
    ct = np.clip(X[2], -1, 1); ph = np.arctan2(X[1], X[0]); out = []
    for m in range(n + 1):
        c = sqrt((2*n + 1)*np.exp(gammaln(n - m + 1) - gammaln(n + m + 1))*(1 if m == 0 else 2))
        P = c*lpmv(m, n, ct); out.append(P*np.cos(m*ph))
        if m: out.append(P*np.sin(m*ph))
    return np.array(out)
def theta(K):
    t = np.linspace(0.05, 200, 400000)
    return ((np.log(ive(0, 2*t)) + 2*t + 2*K)/(2*t)).min()
def check(name, n, coef, circles=300, S=4000):
    N = 400000; X = rng.normal(size=(3, N)); X /= np.linalg.norm(X, axis=0)
    v = np.concatenate([coef @ basis(n, X[:, i:i+50000]) for i in range(0, N, 50000)])
    kap = 0.5*log(np.mean(v**2)) - np.mean(np.log(np.abs(v)))
    s = 2*pi*np.arange(S)/S; z = 0
    for _ in range(circles):
        q, _r = np.linalg.qr(rng.normal(size=(3, 2)))
        w = coef @ basis(n, q[:, [0]]*np.cos(s) + q[:, [1]]*np.sin(s)); z += np.sum(w*np.roll(w, 1) < 0)
    L = pi*z/circles; ts = np.linspace(0.02, 12, 1200)/n
    B = min((2*pi/t)*(0.5*logP(n, np.cosh(2*t)) + kap) for t in ts)
    print("%-22s n=%2d  L/(2 pi n) = %.4f   bound/(2 pi n) = %.4f   kappa = %.4f   Theta(kappa) = %.4f" % (name, n, L/(2*pi*n), min(B/(2*pi*n), 1), kap, min(theta(kap), 1)))
n = 24; d = 2*n + 1
check("random", n, rng.normal(size=d))
check("random", n, rng.normal(size=d))
e = np.zeros(d); e[0] = 1; check("zonal", n, e)
for m in (2, 6, 12): e = np.zeros(d); e[2*m - 1] = 1; check("order m = %d" % m, n, e)
for K in (0.25, 0.5, log(2), 1.0): print("Theta(%.4f) = %.4f,  Theta/j = %.4f" % (K, theta(K), theta(K)/2.404825557695773))
