# Curated by Paata Ivanisvili
# The threshold p* where the odd Gaussian eigenvalue lam(p) of gauss_shoot.py equals 1 (secant method); floating point.
from gauss_shoot import eigen
from scipy.optimize import brentq
import numpy as np
f = lambda p: eigen(p, lo=0.9, hi=1.1, it=80) - 1
ps = brentq(f, 1.115, 1.1156, xtol=1e-12)
print('p* = %.10f   q* = p*/(p*-1) = %.8f   check lam(p*)-1 = %.2e' % (ps, ps/(ps-1), f(ps)))
# for p <= 1.01 the floating-point shooting overflows (q >= 101), so only 1.02 and 1.03 are printed
for p in [1.02, 1.03]:
    print('p=%.3f lam=%.8f   sqrt(2/pi)=%.8f' % (p, eigen(p, lo=0.5, hi=1.2, it=70), np.sqrt(2/np.pi)))
