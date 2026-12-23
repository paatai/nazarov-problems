# Curated by Paata Ivanisvili
# Hostile audit A2: the pointwise inequality used in the short proof of Theorem A2.2 (report, Section 4):
#   (rho^{-k} mu(B(x,rho)))^2 <= C_a int_0^infty min{(r/rho)^k,(r/rho)^{2a}} |U_r(x)|^2 dr/r,   0 < 2a < k,
#   U_r(x) = r^{-k} int psi(|y-x|/r) dmu(y),  psi = k Phi+t Phi',  Phi >= 0 smooth, = 1 on [1,2], support in [1/2,4].
# Tested for multi-scale point masses in R^{k+1} (x itself carries no mass); the largest quotient over many measures and radii must stay bounded.
import numpy as np
rng = np.random.default_rng(6)
def S(t): t = np.clip(t, 0, 1); return t**4*(35-84*t+70*t*t-20*t**3)
def dS(t): t = np.where((t > 0) & (t < 1), t, 0); return 140*t**3*(1-t)**3
Phi = lambda t: S(2*t-1)*(1-S((t-2)/2)); dPhi = lambda t: 2*dS(2*t-1)*(1-S((t-2)/2))-S(2*t-1)*dS((t-2)/2)/2
r = np.geomspace(1e-6, 1e6, 6001); dl = np.log(r[1]/r[0])
for k in (2, 3, 4):
    a = k/6*.9; q = 0; mom = 0
    t = np.linspace(.4, 4.1, 200001); mom = abs(np.trapezoid((k*Phi(t)+t*dPhi(t))*t**(k-1), t))
    for _ in range(300):
        n = rng.integers(1, 60); D = np.exp(rng.uniform(-6, 6, n)) if rng.random() < .5 else np.exp(rng.normal(0, .3, n)); m = np.exp(rng.uniform(-6, 0, n))*D**rng.uniform(0, k)
        T = D[None]/r[:, None]; U = ((k*Phi(T)+T*dPhi(T))@m)*r**(-float(k))
        for rho in np.exp(rng.uniform(-6, 6, 12)):
            lhs = (rho**(-float(k))*m[D < rho].sum())**2; w = np.minimum((r/rho)**k, (r/rho)**(2*a)); rhs = (w*U*U).sum()*dl
            if lhs > 0: q = max(q, lhs/rhs)
    print(f"k={k}, a={a:.2f}: moment of psi {mom:.1e}; largest quotient of the two sides {q:.2f}")
