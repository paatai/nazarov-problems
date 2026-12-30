# Curated by Paata Ivanisvili
# m = 2: T(1) = -2/(2-s) < 0 (elementary), so a zero a lies in (0,1): growth exponent d-1+a in (d-1,d) for every s.
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from mpmath import *
from cross import T
from closed import Tc
for s in ('1.02', '1.1', '1.3', '1.5', '1.7', '1.9', '1.98'):
    s = mpf(s); print(nstr(s, 4), 'T(1-) closed', nstr(Tc(1-mpf(10)**(-12), s), 10), '-2/(2-s)', nstr(-2/(2-s), 10), 'zero a', nstr(findroot(lambda a: Tc(a, s), (mpf('0.001'), mpf('0.999')), solver='anderson', tol=1e-14), 8))
