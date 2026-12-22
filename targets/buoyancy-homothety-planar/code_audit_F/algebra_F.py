# Computer algebra for the audit F: Lemmas 1, 2, 3, 6, 7, the equality case, the affine invariance.
# Every printed line must be 0 (or True).
import sympy as sp

s, A, x, k = sp.symbols('s A x k', positive=True)

print("== Lemma 1: chain rule from the first derivatives of the integrals")
t, l, m, P, Q, I2 = sp.symbols('t l m P Q I2')
# S_tau=-l, S_theta=l m; P_tau=-tau l, P_theta=Q+tau l m; Q_tau=-l m, Q_theta=-P+int r^2 dr
t_s, t_th = 1/(-l), -(l*m)/(-l)
Phi_s = (-t*l)*t_s
Phi_th = (-t*l)*t_th + Q + t*l*m
Phi_thth = (-l*m)*t_th + (-P + I2)
r = sp.symbols('r')
I2val = sp.integrate(r**2, (r, m - l/2, m + l/2))
print(sp.simplify(Phi_s - t), sp.simplify(Phi_th - Q), sp.simplify((P + Phi_thth).subs(I2, I2val) - l**3/12), sp.simplify(t_th - m))
print("wedge: <tau e + tau tan(eta/2) e', e(theta+eta)> - tau =",
      sp.simplify((sp.cos(x) + sp.tan(x/2)*sp.sin(x) - 1).rewrite(sp.exp)))

print("== Lemmas 2, 3: integrands")
L = sp.Function('L', positive=True)(s)
Phiss = -1/L
print(sp.simplify(sp.diff(L**3/12, s) - L**2*sp.diff(L, s)/4),
      sp.simplify(Phiss*L**2*sp.diff(L, s)/4 + sp.diff(L**2, s)/8),        # F' = -(1/8) J'
      sp.simplify(sp.Rational(1, 2)*Phiss*L**3/12 + L**2/24))              # <<Phi,Phi_ss>> = -J/24

print("== Lemma 6")
a = sp.Function('a', positive=True)(s)
ap = sp.diff(a, s)
app = sp.diff(a, s, 2)
J = 3*(2*A - app)                 # Lemma 3
F = A - J/8                       # Lemma 2
D = (ap/2)**2 - a*F               # definition of D, with <<Phi,Phi_s>> = a'/2
G = (ap**2/2 - 2*A*a)/a**sp.Rational(4, 3)
print(sp.simplify(G - (2*D*a**sp.Rational(-4, 3) - J*a**sp.Rational(-1, 3)/4)))
print(sp.simplify(sp.diff(G, s) + sp.Rational(8, 3)*ap*D*a**sp.Rational(-7, 3)))

print("== Lemma 7 (s = x^3)")
R, H, h1 = sp.symbols('R H h1', positive=True)
ell = 2*sp.sqrt(2*R*H)
S = sp.integrate(ell, (H, 0, h1))
print(sp.simplify(S - sp.Rational(4, 3)*sp.sqrt(2*R)*h1**sp.Rational(3, 2)), sp.simplify(ell.subs(H, h1)**3/(12*S) - R))
sg = sp.symbols('sigma', positive=True)
a1 = sp.integrate(2*A - k*sg**sp.Rational(2, 3)/3, (sg, 0, s))
a0 = sp.integrate(a1.subs(s, sg), (sg, 0, s))
print(sp.simplify(a1 - (2*A*s - k*s**sp.Rational(5, 3)/5)), sp.simplify(a0 - (A*s**2 - sp.Rational(3, 40)*k*s**sp.Rational(8, 3))))
num = sp.expand((a1**2/2 - 2*A*a0).subs(s, x**3))
print("coefficients of s^2 and s^(8/3)+A k/4:", num.coeff(x, 6), sp.simplify(num.coeff(x, 8) + A*k/4), "; next power of x:", sp.Poly(num, x).monoms())
print("G(0+) + k A^(-1/3)/4 =", sp.simplify(sp.limit((num/x**8)/(a0.subs(s, x**3)/x**6)**sp.Rational(4, 3), x, 0) + k*A**sp.Rational(-1, 3)/4))

print("== Equality case D = 0")
th = sp.symbols('theta', real=True)
f = sp.Function('f', positive=True)(th)
kap = sp.symbols('kappa', positive=True)
q, b, ll = sp.symbols('q b l', positive=True)
print(sp.simplify((1/(q*ll))**3*(ll**3/(12*b)) - 1/(12*b*q**3)))            # f^3 (f+f'') = 1/(12 b q^3)
fpp = kap*f**-3 - f
E2 = sp.diff(f, th)**2 + f**2 + kap*f**-2
print(sp.simplify(sp.diff(E2, th).subs(sp.diff(f, th, 2), fpp)))
print(sp.simplify((sp.diff(f**2, th, 2)).subs(sp.diff(f, th, 2), fpp) - (2*E2 - 4*f**2)))   # (f^2)'' = 4E - 4 f^2, 2E = E2
q11, q12, q22 = sp.symbols('q11 q12 q22', real=True)
qf = q11*sp.cos(th)**2 + 2*q12*sp.sin(th)*sp.cos(th) + q22*sp.sin(th)**2
print(sp.simplify(qf - ((q11+q22)/2 + (q11-q22)/2*sp.cos(2*th) + q12*sp.sin(2*th))))
print("f=sqrt(<Qe,e>): f^3 (f+f'') - det Q =",
      sp.simplify(sp.expand_trig(sp.simplify(qf**2 + qf*sp.diff(qf, th, 2)/2 - sp.diff(qf, th)**2/4)) - (q11*q22-q12**2)))

print("== Affine maps, det of any sign: h_K(e) = h_{TK}(v), v = T^{-t} e")
p, q_, r_, w = sp.symbols('p q r w', real=True)
T = sp.Matrix([[p, q_], [r_, w]])
Ti = T.inv().T
e, ep = sp.Matrix([sp.cos(th), sp.sin(th)]), sp.Matrix([-sp.sin(th), sp.cos(th)])
v, vp = Ti*e, Ti*ep
print("det(v, v') det T - 1 =", sp.simplify((v[0]*vp[1]-v[1]*vp[0])*T.det() - 1))
# R_K(theta) = <v^perp, v'>^2 R_{TK}(phi)/|v|^3 = R_{TK}/((det T)^2 |v|^3), dphi = |det(v,v')|/|v|^2 dtheta
dT, nv, RK = sp.symbols('d n R_K', positive=True)   # d = |det T|, n = |v|
print("Omega(TK) integrand / (d^(1/3) R_K^(2/3)) - 1 =",
      sp.simplify(sp.powdenest((RK*dT**2*nv**3)**sp.Rational(2, 3)/(dT*nv**2)/(dT**sp.Rational(1, 3)*RK**sp.Rational(2, 3)), force=True) - 1))
