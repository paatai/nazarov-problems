# Sanity checks (numerical, not proofs) of the constants used in constructor_C.md, sections 1-2.
import mpmath as mp
mp.mp.dps = 30

def cp(p):
    return p*mp.power(2, p/2)/mp.gamma(1-p/2)
# (a) the representation identity itself is checked in rep_check.py
# (b) c_p/delta on [1.5,2)
mx = 0
for k in range(1, 2001):
    p = mp.mpf(2) - mp.mpf(k)/4000   # delta from 1/4000 to 1/2
    r = cp(p)/(2-p)
    mx = max(mx, r)
print('max c_p/delta on p in [1.5, 2):', mp.nstr(mx, 10), ' (claimed <= 2.26)')
print('min_x Gamma(x) on (1,2):', mp.nstr(mp.findroot(lambda x: mp.digamma(x), 1.46), 10), mp.nstr(mp.gamma(mp.findroot(lambda x: mp.digamma(x), 1.46)), 10))
# (c) C3 = max |3r - r^3| exp(-r^2/2)
f = lambda r: abs(3*r - r**3)*mp.e**(-r**2/2)
r1 = mp.findroot(lambda r: -r**4+6*r**2-3, 0.74)
r2 = mp.findroot(lambda r: -r**4+6*r**2-3, 2.33)
print('C3 candidates:', mp.nstr(f(r1), 12), mp.nstr(f(r2), 12))
C3 = f(r1)
EG3 = 2*mp.sqrt(2/mp.pi)
print('E|G|^3 =', mp.nstr(EG3, 12), ' C3*(1+E|G|^3)/6 =', mp.nstr(C3*(1+EG3)/6, 12), ' (claimed <= 0.6)')
