# Curated by Paata Ivanisvili
"""Remark of audit A5 (Section 7 of the report): for smooth f >= 0 in L^p0, q = 2/(n-2),
   I(f) = int (-Delta f)(y) Lambda(y) dy <= 0,   Lambda(y) = int |x-y|^{2-n} (f(x)^q - f(y)^q)^+ dx.
Test for radial f (not necessarily monotone): |S|^{-1} int_{|x|=t} |x-y|^{2-n} = max(t,|y|)^{2-n}."""
import numpy as np
rng = np.random.default_rng(2)
rho = np.exp(np.linspace(-9, 9, 3001)); dl = np.log(rho[1]/rho[0])
def I(n, f, lap):
    q = 2/(n-2); fq = f**q; P = np.maximum(fq[None, :]-fq[:, None], 0); K = np.maximum(rho[None, :], rho[:, None])**(2.-n)
    Lam = (K*P*rho[None, :]**n).sum(1)*dl; w = -lap*Lam*rho**n*dl; return w.sum(), np.abs(w).sum()
for n in (3, 4, 5, 7):
    p0 = n/(n-2); worst = -9
    for t in range(60):
        m = rng.integers(1, 5); f = 0*rho; lap = 0*rho
        for _ in range(m):                                                      # sums of c (1+(rho/r)^2)^{-s}, s > (n-2)/2, and Gaussians times rho^2
            c, r = rng.uniform(.1, 1)*10**rng.uniform(-1, 1), 10**rng.uniform(-1.3, 1.3); x = (rho/r)**2
            if rng.random() < .6:
                s = (n-2)/2*(1+10**rng.uniform(-1, .5)); f += c*(1+x)**-s; lap += c/r**2*(-2*s*n*(1+x)**(-s-1)+4*s*(s+1)*x*(1+x)**(-s-2))
            else:
                e = np.exp(-np.minimum(x, 700)); f += c*x*e; lap += c/r**2*e*(2*n-(2*n+8)*x+4*x*x+0*x)   # Delta(x e^{-x}), x = rho^2/r^2
        a, b = I(n, f, lap); worst = max(worst, a/b)
    print('n=%d: 60 radial functions, max of I/int|.| = %.4f (must be <= 0)' % (n, worst))
