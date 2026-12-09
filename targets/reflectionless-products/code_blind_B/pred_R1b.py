"""Prediction ell = -A(gamma) int g(t) t^{p} dnu(t) (pointwise criterion, int g dnu = 0) for gamma=beta/2+0.1."""
import mpmath as mp
from check_R1 import A_plus
mp.mp.dps = 25
for b in ['0.5', '0.8']:
    b = mp.mpf(b); g = b/2 + mp.mpf('0.1'); p = 1 + g - b
    mom = lambda c, a0, b0: a0*2**(c+3)*mp.beta(c+1,3) + b0*2**(c+4)*mp.beta(c+2,3)
    a0 = mp.mpf(1)/4
    I0 = 2**(g+3)*mp.beta(g+1,3); I1 = 2**(g+4)*mp.beta(g+2,3); b0 = -a0*I0/I1
    print(mp.nstr(b,2), "predicted ell =", mp.nstr(-A_plus(b,g)*mom(g+p,a0,b0), 12))
