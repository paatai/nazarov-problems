# Curated by Paata Ivanisvili
"""Hostile audit: exact checks of identities used in constructor_A.md (sympy) and of the exponents in Proposition 6.1."""
import sympy as sp
from fractions import Fraction as Q

# (4.4): determinant of the Hessian of F(h), F(z) = z + z^2/2, h = J1 - B(J2)
J1, J2 = sp.symbols('J1 J2'); B = sp.Function('B'); h = J1 - B(J2); F = h + h**2/2
H = sp.hessian(F, (J1, J2)); print("(4.4) det D^2F(h) = -(1+h)B'':", sp.simplify(H.det() + (1 + h)*sp.diff(B(J2), J2, 2)) == 0)

# (4.2): homological equations for P = I1*beta(r), r = I2/I1, beta = 1 - eps*B(r); X_P G = P_I . G_phi for P independent of phi
I1, I2, e = sp.symbols('I1 I2 eps', positive=True); r = sp.symbols('r'); b = sp.Function('b')
P = I1*(1 - e*b(I2/I1)); w1, w2 = sp.diff(P, I1).doit(), sp.diff(P, I2).doit()
bp = sp.Derivative(b(r), r)
print("(4.2) dP/dI2 = -eps B'(r):", sp.simplify((w2 + e*sp.diff(b(r), r).subs(r, I2/I1)).doit()) == 0,
      "; Euler I.dP/dI = P:", sp.simplify((I1*w1 + I2*w2 - P).doit()) == 0)

# (4.5), (4.6): rescaling
m, s, a1, a2, J, Jp, o1, o2 = sp.symbols('m s a1 a2 J Jp o1 o2')
al1, al1p, al2, al2p = sp.symbols('al1 al1p al2 al2p')
D1 = m*(s*al1p - 1) - m*(al1 - 1); D2 = s*al2p - al2
print("(C4) omega~.Delta = m omega.(s alpha' - alpha):", sp.expand(o1*D1 + o2*D2 - m*(o1*(s*al1p - al1) + (o2/m)*(s*al2p - al2))) == 0)

# normal form: X_G2 (w.eta) + (1/2)<A eta,eta> = (1/2)<A_T eta,eta> if w.dZ = A - A_T
th1, th2, e1, e2, W1, W2 = sp.symbols('th1 th2 e1 e2 W1 W2'); Z = sp.Matrix(2, 2, lambda i, j: sp.Function('Z%d%d' % (min(i, j), max(i, j)))(th1, th2))
et = sp.Matrix([e1, e2]); G2 = (et.T*Z*et)[0]/2; X = lambda K: sum(sp.diff(G2, x)*sp.diff(K, t) - sp.diff(G2, t)*sp.diff(K, x) for t, x in ((th1, e1), (th2, e2)))
lin = W1*e1 + W2*e2; quad = sum(W*sp.diff(G2, t) for W, t in ((W1, th1), (W2, th2)))
print("Lemma 3.1: X_{G2}(omega.eta) = -(1/2)<(omega.dZ)eta,eta>:", sp.expand(X(lin) + quad) == 0)

# (H3) for the limit function b_inf = cos 2phi (phi = longitude about e2): on C_x one has |d_tau b_inf| = 2|sin 2phi||x2|/(1-z2^2), and
# x2^2/(1-z2^2) = x2^2 + (x1 cos phi + x3 sin phi)^2, so the two values at phi = +-phi0 differ by 4|sin 2phi0| |x1 x3 sin 2phi0|/|x2|.
import numpy as np
rng = np.random.default_rng(1); worst = 0.0
for _ in range(2000):
    x = rng.normal(size=3); x /= np.linalg.norm(x); E = rng.uniform(-.95, .95); p0 = .5*np.arccos(E)
    if min(abs(x)) < .05: continue
    vals = []
    for ph in (p0, -p0):
        w = x[0]*np.cos(ph) + x[2]*np.sin(ph); c = 1/np.sqrt(1 + (w/x[1])**2); z = np.array([c*np.cos(ph), -c*w/x[1], c*np.sin(ph)])
        ta = np.cross(x, z); f_ = lambda s: (lambda q: (q[0]**2 - q[2]**2)/(q[0]**2 + q[2]**2))(np.cos(s)*z + np.sin(s)*ta)
        d = (f_(1e-6) - f_(-1e-6))/2e-6; vals.append(abs(d)); worst = max(worst, abs(z @ x), abs(f_(0) - E))
        worst = max(worst, abs(abs(d) - 2*np.sin(2*p0)*abs(x[1])/(1 - z[1]**2))/max(1, abs(d)))
    worst = max(worst, abs(abs(vals[0] - vals[1]) - 4*np.sin(2*p0)**2*abs(x[0]*x[2])/abs(x[1]))/max(1, max(vals)))
print("(H3) for cos 2phi: formulas for |d_tau b| and for the difference of the two values, largest relative error %.1e" % worst)

# Proposition 6.1: exponents of R.  cell length s1, |J| = R^-9/10, partners R*rho*R^{1/10}, cells 1 + R^{-2}/(rho s1), measure R^-3/rho
s1, Jl = Q(-19, 10), Q(-9, 10); best = None
for rho in (Q(-4, 5), Q(0)):
    partners = 1 + rho + Q(1, 10); cells = max(Q(0), -2 - rho - s1); meas = -3 - rho
    tot = partners + cells + meas; best = tot if best is None else max(best, tot)
    print("  rho = R^%s: partners R^%s, cells R^%s, measure per cell R^%s, product R^%s" % (rho, partners, cells, meas, tot))
print("Proposition 6.1: total exponent", 2 + (-Jl) + best, "= 2 - 3/10:", 2 + (-Jl) + best == 2 - Q(3, 10))
print("Corollary 6.2: measure of the bad set R^%s (summable over R_n)" % (2 - Q(3, 10) - (2 - Q(1, 10))))
print("quasimode error h*(h+varpi)^6 with varpi = h^{9/10}: h^%s <= h^4" % (1 + 6*Q(9, 10)))
