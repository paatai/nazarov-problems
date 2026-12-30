# Curated by Paata Ivanisvili
# N017 audit, Part I. (1) exponents for n = 1..8. (2) estimate (1.4) for n = 1 on kernels with bounded separate, but unbounded mixed derivatives.
from fractions import Fraction as F
import numpy as np
for n in range(1, 9):
    g = F(1, 4*n+2)
    assert (n+1)*(1-g)-n*g == n+F(1, 2)                      # (4.3), first exponent; twice it = 2n+1 > 2n
    assert (n+F(1, 2))*(1-g)-n*g >= n                         # (4.3), second exponent
    assert g < F(1, 2*n+1) and (n+1)*(1-g) >= 1               # tail exponent > 2n; (5.3)
print("exponents: correct for n = 1..8")
# n = 1: k_N(x,y) = 1/(y-x) + N^-2 sin(N x) sin(N y) for |x| <= 1/4, 1 <= y <= 3.  D_x^j, D_y^j bounded for j <= 2; D_x^2 D_y of size N.
def rho(x, y, N, l):                                          # k - Taylor polynomial of degree 1 in x at c_J = 0
    k = 1/(y-x)+np.sin(N*x)*np.sin(N*y)/N**2
    return k-(1/y)-x*(1/y**2+np.sin(N*y)/N)
eta = 1/8; rng = np.random.default_rng(0)
for N in (1e1, 1e2, 1e3, 1e4):
    hol, lip = 0, 0
    for l in 2.0**-np.arange(3, 14):
        x = np.linspace(-l/2, l/2, 201)[:, None]; y = 1+2*rng.random(400); t = 2.0**-rng.uniform(3, 18, 400); d = np.abs(rho(x, y, N, l)-rho(x, y+t, N, l)).max(0)
        hol = max(hol, (d/(l**1.5*t**eta)).max()); lip = max(lip, (d/(l**1.5*t)).max())
    print("N = %.0e: max |rho(x,y)-rho(x,y')| / (l^{3/2} t^{1/8}) = %.3f   (with t instead of t^{1/8}: %.1f)" % (N, hol, lip))
print("(1.4) stays bounded as N grows; a Lipschitz estimate would not: the Hoelder exponent is the price for not assuming mixed derivatives")
