# Curated by Paata Ivanisvili
# xi_0: zero of E(.,pi); compare with the values printed in Remark 8.1. Two independent formulas for phi''.
from mpmath import *
mp.dps = 25
def E(xi, s, zeta=pi, M=60):
    c1 = quad(lambda u: (1+u*u)**(-(s+1)/2), [-inf, 0, inf]); b = s-1
    c2 = 2*(-gamma(-s)*cos(pi*s/2))                       # int (1-cos u)|u|^{-s-1} du, 0<s<2
    nu = (2-s)/2                                          # phi_xi(v) = const * (v/xi)^nu ... K_nu
    # phi_xi(v) = int U cos(xi u) du, U = r^{1-s}/(s-1): closed form with the Bessel function K
    def phi(v): return 2*sqrt(pi)/gamma((s-1)/2)*(2*v/xi)**((2-s)/2)*besselk((2-s)/2, xi*v)/(s-1)
    S = mpf(0)
    for m in range(1, M):
        S += diff(phi, m, 2)*cos(zeta*m)
        if m > 3 and abs(diff(phi, m, 2)) < mpf(10)**(-18): break
    return c2*xi**s + 2*S - 2*b*c1*zeta_(s)
def zeta_(s): return zeta(s)
import builtins
def T_direct(xi, s): return None
if __name__ == '__main__':
    # check of phi against direct integration
    s = mpf('1.5'); xi = mpf(2); v = mpf(1)
    nu = (2-s)/2
    ph = 2*sqrt(pi)/gamma((s-1)/2)*(2*v/xi)**nu*besselk(nu, xi*v)/(s-1)
    di = 2*quadosc(lambda u: (u*u+v*v)**((1-s)/2)/(s-1)*cos(xi*u), [0, inf], omega=xi)
    print('phi', nstr(ph, 12), nstr(di, 12))
    for sd in ['-0.9', '-0.7', '-0.5', '-0.3', '-0.1']:
        s = 2+mpf(sd)
        print(sd, nstr(findroot(lambda x: E(x, s), mpf('1.8')), 8))
