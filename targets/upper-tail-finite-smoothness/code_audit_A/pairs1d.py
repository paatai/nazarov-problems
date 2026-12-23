# Curated by Paata Ivanisvili
# Test of (E2), section 9 of audit_hostile_A.md, in the simplest nontrivial case: m=1, a parent and one child.
# Kac-Rice (exact up to quadrature / Monte Carlo over the conditional Gaussian) for the mean number of pairs
#   x1 in [0,1]: F'(x1)=0, |F(x1)| <= h1;   x2 with d <= |x2-x1| <= 2d: F'(x2)=0, |F(x2)| <= h2 d^gamma.
# (E2) predicts  mean <= C h1 h2  uniformly in the separation d, i.e. NO factor 1/d for the position of the child.
# Matern field with nu_M = 5/2 (s=3, gamma=5/2 > 2): F is C^2, so F'' is needed at two points only.
import numpy as np
from numpy.polynomial.legendre import leggauss
import mpmath as mp
rng = np.random.default_rng(5)
mp.mp.dps = 60
lam = mp.mpf(2)

def cov_derivs(t):
    # k(t) = (1 + a + a^2/3) e^{-a}, a = lam |t|;  derivatives d^j/dt^j for j=0..4 at t>0 (the 4th exists: spectral density ~ xi^-6)
    t = mp.mpf(t)
    f = lambda u: (1 + lam*u + (lam*u)**2/3) * mp.e**(-lam*u)
    a = lam*t; e = mp.e**(-a)
    d0 = (1 + a + a**2/3)*e
    d1 = -lam*(a + a**2)/3*e
    d2 = -lam**2*(1 + a - a**2)/3*e
    d3 = lam**3*(3*a - a**2)/3*e
    d4 = lam**4*(3 - 5*a + a**2)/3*e
    return [d0, d1, d2, d3, d4]

def joint(t):
    # vector (F(0),F'(0),F(t),F'(t),F''(0),F''(t)); Cov(F^(i)(x),F^(j)(y)) = (-1)^j k^{(i+j)}(x-y)
    k0 = cov_derivs(0); kt = cov_derivs(t)      # kt[n] = k^{(n)}(t); k even: k^{(n)}(-t) = (-1)^n k^{(n)}(t)
    pts = [(0, 0), (0, 1), (1, 0), (1, 1), (0, 2), (1, 2)]
    S = mp.zeros(6)
    for a, (p, i) in enumerate(pts):
        for b, (q, j) in enumerate(pts):
            n = i + j
            if p == q: v = k0[n] if n % 2 == 0 else mp.mpf(0)
            else:
                sgn = 1 if (p, q) == (1, 0) else (-1)**n
                v = sgn * kt[n]
            S[a, b] = (-1)**j * v
    return S

def mean_pairs(d, h1, h2, g=2.5):
    xs, ws = leggauss(6)
    tot = 0.0
    for x, w in zip(xs, ws):
        t = d * (1.5 + 0.5*x); S = joint(t)
        A = S[0:4, 0:4]; B = S[4:6, 0:4]; C = S[4:6, 4:6]
        Ai = A**-1; det = mp.det(A)
        M = B*Ai; V = C - M*B.T
        V = np.array([[float(V[i, j]) for j in range(2)] for i in range(2)]); L = np.linalg.cholesky(V + 1e-300*np.eye(2))
        u, wu = leggauss(40)
        # integrate over v2 in [-h2 d^g, h2 d^g] and v1 in [-h1,h1] (v1 - v2 lives on the scale d^g)
        z = rng.standard_normal((2, 4000)); LZ = L @ z
        inner = 0.0
        v2s = h2*d**g*u; 
        for v2, w2 in zip(v2s, wu):
            hi = min(h1, abs(v2) + 40*float(t)**g)
            for v1, w1 in zip(hi*u, wu):
                v = mp.matrix([v1, 0, v2, 0])
                q = float((v.T*Ai*v)[0]); 
                if q > 80: continue
                mu = M*v
                val = np.mean(np.abs((float(mu[0]) + LZ[0])*(float(mu[1]) + LZ[1])))
                inner += w1*hi*w2*h2*d**g*val*np.exp(-q/2)
        dens = 1/float(mp.sqrt(det))/(2*np.pi)**2
        tot += 2*w*0.5*d*inner*dens          # factor 2: child on either side
    return tot

for h2 in [0.1]:
    for d in [0.2, 0.05, 0.0125, 0.003125]:
        for h1 in [d**2.5]:                  # r_1 = delta_child: the tightest admissible case
            v = mean_pairs(d, h1, h2)
            print(f"d={d:9.6f} h1={h1:9.2e} h2={h2}: mean number of pairs / (h1 h2) = {v/(h1*h2):9.4f}   (union over positions would allow ~1/d = {1/d:7.0f})", flush=True)
