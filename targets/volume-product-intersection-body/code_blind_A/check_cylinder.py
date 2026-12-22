# Isotropic position is needed in 1.2: for D x [-L,L], L -> infinity, S^3 (int A^3)^4 / (144 pi^2 |K|^2 (int A^4)^3) -> (4/9) I_3^4/I_4^3,
# I_p = int_0^inf (G(s)/s)^p ds,  G(s) = area of {(x,y) in D: |x| <= s}.  (Information only.)
from mpmath import mp, quad, sqrt, asin, pi, mpf, inf
mp.dps=20
G=lambda s: 2*(s*sqrt(1-s*s)+asin(s)) if s<1 else pi
I=lambda p: quad(lambda s:(G(s)/s)**p,[mpf(10)**-12,.5,1])+pi**p/(p-1)
print('I3',I(3),'I4',I(4),'limit of the quotient',mpf(4)/9*I(3)**4/I(4)**3)
