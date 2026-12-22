# Curated by Paata Ivanisvili
# Exact checks of the algebraic identities printed in main.tex (sympy).
import sympy as sp
from sympy import Rational as Q

y, x, tau, eps, r, z, w = sp.symbols('y x tau epsilon r z w', real=True)
H = sp.Function('H')(y)
G = sp.Function('G')(y)
p = lambda F: F - y*sp.diff(F, y)
q = lambda F: p(F) + (1-y**2)*sp.diff(F, y, 2)
X = lambda F: y*F + (1-y**2)*sp.diff(F, y)
S = sp.simplify
print("(2.1) X'=q      :", S(sp.diff(X(H), y) - q(H)) == 0)
print("(2.1) p'=-yH''  :", S(sp.diff(p(H), y) + y*sp.diff(H, y, 2)) == 0)
print("(2.1) third     :", S(sp.diff((1-y**2)*p(H)**2, y) + 2*y*p(H)*q(H)) == 0)
N = lambda F: x*(1-y**2)*p(F)**2 - (1-x)*(tau-X(F))**2
print("(2.2) N_1       :", sp.expand(N(sp.Integer(1)) - (x-(y-(1-x)*tau)**2-x*(1-x)*tau**2)) == 0)
print("(2.6) d_y N     :", S(sp.diff(N(H), y) - (-2*x*y*p(H)*q(H)+2*(1-x)*(tau-X(H))*q(H))) == 0)
dN = sp.diff(N(H+r*G).doit(), r).subs(r, 0).doit()
lhs = q(H)*dN - sp.diff(N(H), y)*X(G)
print("bracket Lemma2.5:", S(sp.expand(lhs - 2*x*p(H)*q(H)*G)) == 0)

# Lemma 6.1 : first order in eps with a general odd polynomial of degree 9, and symbolic d (m = (d-2)/2)
d = sp.symbols('d', positive=True)
m = (d-2)/2
c = sp.symbols('c1:6')
a = sum(c[k]*y**(2*k+1) for k in range(5))
al = sp.diff(a, y)
gam = lambda j: sp.prod([sp.Integer(2*i+1)/(2*i+d-1) for i in range(j)]) if j else sp.Integer(1)
albar = sum(c[k]*(2*k+1)*gam(k)*z**(2*k) for k in range(5))        # mean of al at z
Ha = 1+eps*a
first = lambda e: sp.diff(e, eps).subs(eps, 0)
# N(x,y) with tau = eps*albar(z), x = z^2
Nx = N(Ha).subs(tau, eps*albar).subs(x, z**2)
Sigma = sp.expand(first(Nx)/2)
print("L.6.1 Sigma odd :", sp.expand(Sigma+Sigma.subs(y, -y)) == 0)
print("L.6.1 Sigma(x,z):", sp.simplify(sp.expand(Sigma.subs(y, z) - z*(1-z**2)*(albar-al.subs(y, z)))) == 0)
yp1 = (1-z**2)*(albar-al.subs(y, z))           # y_+ = z + eps*yp1
expr = (x*y*p(Ha)+(1-x)*(X(Ha)-tau)).subs(tau, eps*albar).subs(x, z**2)
e1 = first(expr.subs(y, z+eps*yp1))
print("xyp+(1-x)(X-tau):", sp.simplify(sp.expand(e1 - z*(a-y*al).subs(y, z))) == 0)
A = (a-y*al).subs(y, z); ap = sp.diff(al, y).subs(y, z); ALm = albar-al.subs(y, z)
vs = (m-1)*(2*A+(1-z**2)*ap)+(A+(1-z**2)*ap)-(1-z**2)*ALm/z-(d-3)*A
print("varsigma        :", sp.simplify(sp.expand(vs-(1-z**2)*(m*ap-ALm/z))) == 0)

# Lemma 6.2
def rho(j, dd):
    g = sp.prod([sp.Rational(1)*(2*i+1)/(2*i+dd-1) for i in range(j)])
    return sp.simplify(g/(1-g))
D3 = sp.Poly(sp.expand(w*(w-1)**2*(w-Q(4, 5))), w)
co = {mon[0]: cf for mon, cf in D3.terms()}
s3 = sum(j*co.get(j, 0)*rho(j, 3) for j in range(1, 5))
print("sigma_3         :", s3, s3 == Q(184, 25575))
D = d-1
s = 2*(rho(2, d)-3*rho(3, d)+2*rho(4, d))
F = 6*D*(D-3)*(D+1)*(D+2)*(D+5)/((D-1)*(D+3)*(D+7)*(D**2+7*D+15)*(D**2+6*D+15))
print("sigma_d formula :", sp.simplify(s-F) == 0)
DD = sp.symbols('D')
print("numerator       :", sp.expand(3*DD*(DD-3)*(DD+1)*(DD+2)*(DD+5) - 3*(DD**5+5*DD**4-7*DD**3-41*DD**2-30*DD)) == 0)
print("rho2,3,4        :", [sp.simplify(rho(2, d)-3/((D-1)*(D+3))) == 0,
      sp.simplify(rho(3, d)-15/((D-1)*(D**2+7*D+15))) == 0,
      sp.simplify(rho(4, d)-105/((D-1)*(D+7)*(D**2+6*D+15))) == 0])
print("sigma_d, d=4..9 :", [sp.nsimplify(F.subs(d, k)) for k in range(4, 10)])

# Remark 8.1 (d=4)
v = sp.symbols('v', positive=True)
f1 = sp.Function('f1'); f2 = sp.Function('f2'); I1 = sp.Function('I1'); I2 = sp.Function('I2'); I12 = sp.Function('I12')
sub = {sp.Derivative(I1(v), v): f1(v), sp.Derivative(I2(v), v): f2(v), sp.Derivative(I12(v), v): f1(v)*f2(v)}
b1 = I1(v)/v; b2 = I2(v)/v; F4 = I12(v)/v-b1*b2
e = (v*sp.diff(F4, v)+F4).subs(sub)
print("Remark 8.1      :", sp.simplify(e-(f1(v)-b1)*(f2(v)-b2)) == 0)
# Remark 6.4 : d=4 : q/(y p^{d-3}) ratio at y0 when p(y0)=p(-y0), and  r' = -y q/sqrt(1-y^2)
print("r' formula      :", sp.simplify(sp.diff(sp.sqrt(1-y**2)*p(H), y)+y*q(H)/sp.sqrt(1-y**2)) == 0)
