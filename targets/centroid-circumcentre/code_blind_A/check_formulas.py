# Exact and numerical checks of the formulas used in the proofs (Sections 4-7 of the report).
import sympy as sp
from mpmath import mp, mpf, quad, sqrt as msqrt, diff, pi as mpi
from constants import c
x, d = sp.symbols('x d', positive=True)
ok = lambda n, e: print(('OK   ' if e else 'FAIL ')+n)
for D in range(2, 9):
    g = sp.Rational(D, D+1); K = sp.Rational(1, (D-1)*D*(D+1))
    I = lambda f: sp.integrate(sp.expand(f), (x, 0, 1))
    a = I((x-g)*x**(D-1)) == 0 and I((x-g)*x**(D-2)) == -K and I((g-x)*x**(D-2)*(1-x)) == K
    b = I((x-g)**2*x**(D-2)) == sp.Rational(1, (D-1)*(D+1)**2)
    e = True
    if D > 2:
        F1 = I((x-g)**2*x**(D-3)); F2 = I((x-g)**2*x**(D-2)); L = sp.Rational((D-2)*(D+1), D)
        e = F1 == sp.Rational(D*D+D+2, D*(D-1)*(D-2)*(D+1)**2) and L*(F1-F2) == K*(3+sp.Rational(2, D)) and L*F2 == K*(D-2)
    ok('d=%d: (4.2), T_2, second moments' % D, a and b and e)
ok('polynomial of Step 5(i)', sp.expand((d-2)*(d+1)*(3*d+2)**2-(3*d*d-2)**2-(3*d**3-14*d**2-28*d-12)) == 0)
ok('e_d > f_d for d=2..6', all(sp.N(e-sp.Rational(3*D*D-2, (3*D+2)*(D+1)), 20) > 0 for D, e in zip(range(2, 7), (sp.Rational(4, 3)/sp.pi, 3*sp.pi/16, sp.Rational(32, 15)/sp.pi, 15*sp.pi/64, sp.Rational(256, 105)/sp.pi))))
# d/dsigma of X_sigma at fixed h
s, h, t = sp.symbols('sigma h t', positive=True); rho = sp.sqrt(1-s**2); Rh = sp.Symbol('R_h', positive=True)
X = rho+(Rh-rho)*(t+s)/(h+s); cc = (s/rho+(rho-Rh)/(h+s))/(h+s)
ok('partial_sigma X = -c(h-t)', sp.simplify(sp.diff(X, s)+cc*(h-t)) == 0)
# numerical derivative of Psi against the bound of Step 5(ii)
mp.dps = 20
def Psi(D, sg, gam):
    hh = ((D+1)*gam+sg)/D
    return quad(lambda u: (u-gam)*(u+sg)**(D-2)*msqrt(1-u*u), [hh, 1])-msqrt(1-sg*sg)*(hh+sg)**D/((D-1)*D*(D+1))
bad = 0
for D in (2, 3, 4, 5, 8, 15):
    gam = c(D); s0 = D-(D+1)*gam; prev = 0
    for k in range(0, 19):
        sg = s0*k/19; hh = ((D+1)*gam+sg)/D; th = hh+sg; r = msqrt(1-sg*sg); R = msqrt(1-hh*hh); K = mpf(1)/((D-1)*D*(D+1))
        dp = diff(lambda z: Psi(D, z, gam), sg, h=mpf(10)**-6, direction=1 if k == 0 else 0); B = K*th**(D-1)*(sg*th/r-(2+mpf(2)/D)*r-(D-1)*R)
        if not (dp <= B+mpf(10)**-9 and B < 0): bad += 1; print('violation', D, sg, dp, B)
        P = Psi(D, sg, gam)
        if k and not P < prev: bad += 1
        prev = P
ok('Psi decreasing, Psi\' <= bound < 0 (d=2,3,4,5,8,15)', bad == 0)
# lower bound c_d >= 1-1/d-3 d^(-4/3)
ok('c_d >= 1-1/d-3d^(-4/3), d=2..60', all(c(D) >= 1-mpf(1)/D-3*mpf(D)**(-mpf(4)/3) for D in range(2, 61)))
