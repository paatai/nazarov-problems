# Curated by Paata Ivanisvili
"""Second order at the ball (exact rational arithmetic), h_K = exp(psi), psi a harmonic of degree k with mean square 1, mu = (n-1) lam_k:
  J- : E_nu log(h A) - log(kappa_{n-1}|K|/kappa_n)      = -E_k(1/2+mu) + (1+2 n mu-mu^2)/2
  J+ : E_nu° log(h A) - log(kappa_{n-1}|K|/kappa_n)     =  E_k/2 + (1-4n-2 n mu-mu^2)/2
  (their difference is (E_k-2n)(1+mu), inequality (I) of the coordinator)."""
from fractions import Fraction as F
def lam(n, k):
    r = F(1)
    for i in range(k//2): r *= F(2*i+1, n-1+2*i)
    return (-1)**(k//2)*r
for n in range(3, 11):
    jm, jp = {}, {}
    for k in range(2, 402, 2):
        E = k*(k+n-2); mu = (n-1)*lam(n, k)
        jm[k] = -E*(F(1, 2)+mu)+(1+2*n*mu-mu**2)/2
        jp[k] = F(E, 2)+(1-4*n-2*n*mu-mu**2)/2
        assert jp[k]-jm[k] == (E-2*n)*(1+mu)
    assert jm[2] == 0 and jp[2] == 0
    print("n=%2d: J- for k=4,6,8,10: %s   J+: %s   J- < 0 for all 4<=k<=400: %s   J+ > 0: %s" % (n, [round(float(jm[k]), 2) for k in (4, 6, 8, 10)], [round(float(jp[k]), 2) for k in (4, 6, 8, 10)], all(jm[k] < 0 for k in jm if k > 2), all(jp[k] > 0 for k in jp if k > 2)))
