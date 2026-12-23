# Curated by Paata Ivanisvili
"""Remark 3.3(i): delta(z)=g(z^m), clusters [mj,mj+w], w<m.  The residue classes rho=1,..,w cost nothing.  Which inequality of (2.2) loses?
For one more cluster at j after the clusters at J: in the class rho the exact numbers are
   U=dist^2(C_j, span{C_i : i in J}),  V=dist^2(C_j, span{C_i : i in J (and C_0 if rho=0)}),
the first inequality replaces U by Gamma(j)^2, the second one V by Gamma(p)^2, p=floor((m j+rho-kappa-1)/m), kappa=m max J+w.
Printed for a class rho>=1 (U=V): loss of the first inequality log(Gamma(j)^2/U), loss of the second one log(V/Gamma(p)^2)."""
import mpmath as mp
mp.mp.dps = 40


def coeffs(M, n):                                     # point mass M at 1: exp(-2M z/(1-z))
    d = [mp.mpf(1)]
    for k in range(1, n+1):
        d.append(sum(-2*M*j*d[k-j] for j in range(1, k+1))/k)
    return d


def ip(d, s, t):
    return sum(d[s-i]*d[t-i] for i in range(min(s, t)+1))


for M, J, j in ((5, [1], 3), (5, [1, 3], 8), (20, [2], 5), (20, [2, 5], 12), (3, [4, 9], 20), (20, [6], 14)):
    d = coeffs(mp.mpf(M), j)
    g = lambda S: mp.det(mp.matrix([[ip(d, s, t) for t in S] for s in S]))
    U = g(J+[j])/g(J); p = j-max(J)-1
    print("mass %3d, earlier %s, new %d:  first %.3f   second %.3f" % (M, J, j, mp.log(ip(d, j, j)/U), mp.log(U/ip(d, p, p))))
