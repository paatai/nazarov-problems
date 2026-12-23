# Curated by Paata Ivanisvili
# Independent check of the upper end of the window. The extremal h for sum_{m in B}|h^(m)|^2, ||h||_{4/3}<=1, is a product,
# h = prod psi(z_j), psi = |1+z|^2(1+z)/||1+z||_4^3. Truncate it at A = 2^{b r}: h_A = h 1_{|h|<=A}.
#  mass(b) = int |h_A|^{4/3}:  ->1 if b > b0, ->0 exponentially if b < b0, where b0 = E_nu log2|psi|, d nu = |1+z|^4/6 d mu.
# The upper end of the window must be b0. Also: explicit optimisation of  delta*tau <= [c(s)^2 c(4)^-2 2^{2b(4-s)/(3s)}]^r.
import numpy as np
from math import log, lgamma, log2, sqrt, exp
M = 2**20; th = (np.arange(M)+.5)*2*np.pi/M; a = np.abs(1+np.exp(1j*th))
w = a**4/a.__pow__(4).sum(); lp = 3*np.log2(a)-0.75*log2(6)
b0 = (w*lp).sum(); sd = sqrt((w*lp**2).sum()-b0**2)
print('b0 =', b0, ' closed form', (7/4-.75*log(6))/log(2), ' sd per coordinate', sd)
rng = np.random.default_rng(1)
for r in (50, 200, 800):
    idx = rng.choice(M, size=(4000, r), p=w); S = lp[idx].sum(1)
    print('r=%4d  mass of |h|^{4/3} on {|h|<=2^{br}}: b=0.50: %.3f  b=0.55: %.3f  b=0.586: %.3f  b=0.65: %.3f' %
          (r, *[(S <= b*r).mean() for b in (.5, .55, .586, .65)]))
ln = lambda s: (lgamma(s+1)-2*lgamma(s/2+1))/s/log(2)
for b in (.531, .54, .55, .57, .58, .585, .5859, .5861, .59):
    s = np.linspace(2.001, 4, 200000); f = np.array([ln(x) for x in s[::200]])-ln(4)+b*(4-s[::200])/(3*s[::200])
    k = f.argmin(); print('b=%.4f  min over s of log2 bracket = %.3e at s=%.3f ;  Step 3 exponent %.4f' % (b, f[k], s[::200][k], -2*b/3+.5*(1-log2(1.5)/2)))
