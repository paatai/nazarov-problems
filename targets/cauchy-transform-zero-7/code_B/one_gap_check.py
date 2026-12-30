# Curated by Paata Ivanisvili
# Theorem F(b), inequality (5.1): atom at 0 with one gap: F^2 = (z-a)/(z^2 (z-b)), charge on [a,b], 0 < a < b.
# Z = q + b_2 q^2 + ... (a_j = 1), R = |q| at the level of the interval. Claim: 0 < 4 R b_2 < 4 (real case of |4 R b_2 - 2| < 2).
import numpy as np
N = 400; t, wt = np.polynomial.legendre.leggauss(N); t = (t+1)*np.pi/4; wt = wt*np.pi/4
for a, b in ((1, 1.01), (1, 2), (1, 10), (1, 1000), (1, 1e6)):
    s = a+(b-a)*np.sin(t)**2; g = np.tan(t)/(np.pi*s)*wt*(b-a)*2*np.sin(t)*np.cos(t)
    m = np.sqrt(a/b); c = -np.sum(g/s)                       # C(nu)(0) = -int dbeta/t
    b2 = -c/m
    # q(z) = z exp( (1/m) int log(1-z/t) dbeta(t) ); R = |q(a)|
    x = a*(1-1e-13); R = a*np.exp(np.sum(g*np.log(np.abs(1-a/s)))/m)
    print("b/a = %-9g mass of atom %.6f, total %.10f, 4 R b_2 = %.8f" % (b/a, m, m+g.sum(), 4*R*b2))
