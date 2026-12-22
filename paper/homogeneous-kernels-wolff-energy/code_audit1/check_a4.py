# Curated by Paata Ivanisvili
"""Paper audit 1: Lemma 5.2 on a dense grid (evidence only).  D_n(c) = 4c(1-c^2)^(-a) I_{c^2}(n,a), I = regularized incomplete beta function."""
import numpy as np
from scipy.special import betainc


def f(xi_s, xi_c, n, a):                                        # D_n(cos xi) from the sine and the cosine
    s2 = xi_s**2
    tail = np.where(s2 < .5, 1-betainc(a, n, s2), betainc(n, a, xi_c**2))
    return 4*xi_c*s2**(-a)*tail


al = np.concatenate([np.logspace(-6, np.log10(np.pi/2), 900), np.pi-np.logspace(-6, np.log10(np.pi/2), 900)])
q = 1+np.concatenate([[0.], np.logspace(-6, 4, 500)])
Al, Qq = np.meshgrid(al, q, indexing="ij")
sa, ca = np.sin(Al), np.cos(Al)
r = np.sqrt((Qq-1)**2+4*Qq*np.sin(Al/2)**2)
ok = r >= 1
sb, cb = Qq*sa/r, (1-Qq*ca)/r
sg, cg = sa/r, (Qq-ca)/r
print("sup over p = 1 <= min(q,r) of |Sigma_G-Sigma_Gn| n^(1/2) (pq)^s (q/p) (sin alpha)^(s-2)")
ns = (1, 4, 16, 64, 256, 1024, 4096)
print("   s \\ n " + "".join("%9d" % n for n in ns))
for s in (3.2, 4.5, 7.5, 15.5):
    a = (s-3)/2
    row = []
    for n in ns:
        S = Qq**(-s)*f(sa, ca, n, a)+r**(-s)*f(sb, cb, n, a)+(Qq*r)**(-s)*f(sg, cg, n, a)
        v = np.abs(S)*np.sqrt(n)*Qq**(s+1)*sa**(s-2)
        row.append(np.nanmax(np.where(ok & (Qq < 3e3), v, 0)))
    print("   %4.1f  " % s + "".join("%9.3f" % x for x in row))
