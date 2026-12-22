# Curated by Paata Ivanisvili
# Hostile audit A, Proposition 3 in dimension d = n+1.  Identity  int_{C_u}(d_u phi)^2 = (1/2) int_S |<u,t>| D(t) dt,  D = 2<grad phi,grad X>+X^2+|Hess phi|^2+n|grad phi|^2.
# (1) exact, u = axis of a zonal phi = g(s), g = c1 s+c3 s^3+c5 s^5 with symbolic coefficients: g'(0)^2 = int_0^1 s D(s) (1-s^2)^{(n-2)/2} ds;
# (2) quadrature for zonal phi and a general direction u; (3) control: with n-1 or n+1 instead of n in the last term of D the identity fails.
import sympy as sp, numpy as np
s, c1, c3, c5 = sp.symbols('s c1 c3 c5'); print('Curated by Paata Ivanisvili\n')
def Dz(g, n, last):
    g1, g2 = sp.diff(g, s), sp.diff(g, s, 2); w = 1-s**2; X = w*g2-n*s*g1; return sp.expand(2*g1*sp.diff(X, s)*w+X**2+(w*g2-s*g1)**2+(n-1)*s**2*g1**2+last*g1**2*w)
def mom(k, n): return sp.beta(sp.Rational(k+2, 2), sp.Rational(n, 2)).rewrite(sp.gamma)/2           # int_0^1 s^{k+1}(1-s^2)^{(n-2)/2} ds
g = c1*s+c3*s**3+c5*s**5
for n in range(2, 13):
    out = []
    for last in (n, n-1, n+1):
        P = sp.Poly(Dz(g, n, last), s); I = sum(c*mom(k[0], n) for k, c in P.terms()); out.append(sp.simplify(sp.expand(sp.gammasimp(I)-c1**2)))
    print('(1),(3) n=%d: integral - g\'(0)^2 = %s;   with n-1: %s;   with n+1: %s' % (n, out[0], out[1], out[2]))
x, wt = np.polynomial.legendre.leggauss(80)
for n in (2, 3, 4, 6):
    gg = (0.7*s-1.3*s**3+0.9*s**5); D = sp.lambdify(s, Dz(gg, n, n)); d1 = sp.lambdify(s, sp.diff(gg, s))
    for ca in (0.2, 0.55, 0.9):                                        # ca = <e,u>;  t = cos(al) u + sin(al)(cos(be) e' + ...)
        sa = np.sqrt(1-ca**2); al = np.pi/4*(x+1); be = np.pi/2*(x+1); A, B = np.meshgrid(al, be, indexing='ij'); W = np.outer(wt*np.pi/4, wt*np.pi/2)
        lhs = ca**2*np.sum(wt*np.pi/2*np.sin(be)**(n-2)*d1(sa*np.cos(be))**2); rhs = np.sum(W*np.cos(A)*np.sin(A)**(n-1)*np.sin(B)**(n-2)*D(ca*np.cos(A)+sa*np.sin(A)*np.cos(B)))
        print('(2) n=%d <e,u>=%.2f: left %.10f right %.10f' % (n, ca, lhs, rhs))
# (4) exact: mean value of the second-order part E of s_K(t)+s_K(-t)-2 (halved) for rho^p = 1+p psi, psi = g(s): it is (n(n-p) mean psi^2 + mean |grad psi|^2)/2, the quantity estimated in (7.5)
for n, p in ((2, 1), (2, 2), (3, 2), (4, 3), (5, 3), (6, 4), (7, 5)):
    w = 1-s**2; lap = lambda F: w*sp.diff(F, s, 2)-n*s*sp.diff(F, s); g1, g2 = sp.diff(g, s), sp.diff(g, s, 2); X = lap(g); H2 = (w*g2-s*g1)**2+(n-1)*s**2*g1**2
    chi = sp.Rational(1-p, 2)*g**2+g1**2*w/2; E = n*chi+lap(chi)+(X**2-H2)/2+(n-1)*g*X+sp.Rational(n*(n-1), 2)*g**2; F = (n*(n-p)*g**2+g1**2*w)/2
    I = sum(c*mom(k[0]-1, n) for k, c in sp.Poly(sp.expand(E-F), s).terms()); print('(4) n=%d p=%d: difference of the integrals = %s' % (n, p, sp.simplify(sp.gammasimp(I))))
