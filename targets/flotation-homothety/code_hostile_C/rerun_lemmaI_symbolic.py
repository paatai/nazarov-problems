"""Constructor C: symbolic proof-check of Lemma I (exact curvature identity).

Claims checked (all as polynomial identities in h, h', h'', h''', F, F', F''):
 (1) x = h e + h' e'  =>  det(x,x') = r h,  det(x',x'') = r^2,  r = h + h''.
 (2) y = g e' with g = F/h  =>  det(y,y') = g^2,  det(y',y'') = g^2 + 2 g'^2 - g g''.
 (3) g^2 + 2 g'^2 - g g'' = (F^2 r / h^3) (1 + e1),
     e1 = (2 h F'^2 - h F F'' - 2 h' F F') / (F^2 r).
 (4) reparametrisation invariance: for y = X o psi, det(y',y'')/det(y,y')^3 = [det(X',X'')/det(X,X')^3] o psi.
Hence 1/q(psi) = kappa[y] = q (1+e1) / F^4, i.e. q * q(psi) = F^4/(1+e1)  (Lemma I),
and in polar form  q(psi) = g^6 / (g^2 + 2 g'^2 - g g'')  (classical centro-affine curvature of r = g(phi)).
"""
import sympy as sp

t = sp.symbols('theta', real=True)
h = sp.Function('h')(t)
F = sp.Function('F')(t)
e = sp.Matrix([sp.cos(t), sp.sin(t)])
ep = sp.Matrix([-sp.sin(t), sp.cos(t)])


def det(a, b):
    return sp.simplify(a[0] * b[1] - a[1] * b[0])


r = h + h.diff(t, 2)
x = h * e + h.diff(t) * ep
x1, x2 = x.diff(t), x.diff(t, 2)
ok1 = sp.simplify(det(x, x1) - r * h) == 0 and sp.simplify(det(x1, x2) - r ** 2) == 0
print("(1) det(x,x')=r h and det(x',x'')=r^2 :", ok1)

g = F / h
y = g * ep
y1, y2 = y.diff(t), y.diff(t, 2)
d01 = sp.simplify(det(y, y1) - g ** 2)
d12 = sp.simplify(det(y1, y2) - (g ** 2 + 2 * g.diff(t) ** 2 - g * g.diff(t, 2)))
print("(2) det(y,y')=g^2 :", d01 == 0, "; det(y',y'')=g^2+2g'^2-gg'' :", d12 == 0)

e1 = (2 * h * F.diff(t) ** 2 - h * F * F.diff(t, 2) - 2 * h.diff(t) * F * F.diff(t)) / (F ** 2 * r)
lhs = g ** 2 + 2 * g.diff(t) ** 2 - g * g.diff(t, 2)
rhs = F ** 2 * r / h ** 3 * (1 + e1)
print("(3) g^2+2g'^2-gg'' = F^2 r (1+e1)/h^3 :", sp.simplify(sp.expand(lhs - rhs)) == 0)

# (4) reparametrisation invariance
s = sp.symbols('s', real=True)
X = sp.Matrix([sp.Function('X1')(s), sp.Function('X2')(s)])
psi = sp.Function('psi')(t)
Y = X.subs(s, psi)
Y1, Y2 = Y.diff(t), Y.diff(t, 2)
kY = (Y1[0] * Y2[1] - Y1[1] * Y2[0]) / (Y[0] * Y1[1] - Y[1] * Y1[0]) ** 3
X1, X2 = X.diff(s), X.diff(s, 2)
kX = ((X1[0] * X2[1] - X1[1] * X2[0]) / (X[0] * X1[1] - X[1] * X1[0]) ** 3).subs(s, psi)
print("(4) kappa[X o psi] = kappa[X] o psi :", sp.simplify(kY - kX) == 0)

# (5) consequence: with kappa[x] = 1/q, kappa[y] = det(y',y'')/det(y,y')^3 and q = r h^3:
q = r * h ** 3
kappa_y = rhs / g ** 6            # = det(y',y'')/det(y,y')^3 by (2),(3)
print("(5) q * (1/kappa[y]) = F^4/(1+e1) :", sp.simplify(q / kappa_y - F ** 4 / (1 + e1)) == 0)
