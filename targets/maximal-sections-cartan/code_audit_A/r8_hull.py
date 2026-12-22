# Curated by Paata Ivanisvili
# constructor_A3.md for bodies without smoothness, exact rational arithmetic in Q(sqrt3): K = convex hull of one orbit SU(3) v, v = xi0 q + eta0 q'.  The arc in the chamber consists of two segments with slopes -+1/sqrt3 and a
# corner at v.  All outer normals of the segments lie on the walls.  Everything is divided by C_W.
#   A(q) = int int pi (xi^2-3 eta^2),  A''(q) = 9 A(q) - 8 int int pi (xi^2-eta^2)   [elementary, from (2.1): a(eps,0) = (1/cos 3eps) int int pi r^2 (2 cos 2y cos 2eps - 1)]
#   P(q) = (1/2) f_*(N) int pi^2 ds with f_*(N) = sqrt3/6 on the walls, and P''(q) = (1/2)(sqrt3/6) int pi^2 ds  (second derivative of the wall formula of Lemma 14)
# Checks: (P-A)'' = 9 (P-A);  (3.1);  a_{t eps}^2/|a_tt| <= 4 (P-A).
import sympy as sp
x,e=sp.symbols('x e',real=True); r3=sp.sqrt(3)
for v in ((sp.Integer(1),sp.Integer(0)),(sp.Integer(1),sp.Rational(1,3)),(sp.Integer(2),sp.Rational(-3,5))):
    x0,e0=v; up=x0-(e-e0)/r3; lo=x0+(e-e0)/r3; ep=sp.solve(sp.Eq(up,r3*e),e)[0]; em=sp.solve(sp.Eq(lo,-r3*e),e)[0]; pi_=x*(x**2-3*e**2)
    arcs=((lo,em,e0),(up,e0,ep)); I=lambda g: sp.nsimplify(sum(sp.integrate(sp.expand(sp.integrate(sp.expand(g),(x,r3*sp.Abs(1)*(e if s>0 else -e),X))),(e,a,b)) if a*b>=0 else
        sp.integrate(sp.expand(sp.integrate(sp.expand(g),(x,-r3*e,X))),(e,a,0))+sp.integrate(sp.expand(sp.integrate(sp.expand(g),(x,r3*e,X))),(e,0,b)) for (X,a,b),s in ((arcs[0],1 if em>=0 else -1),(arcs[1],1 if e0>=0 else -1))))
    J=lambda g: sum(sp.integrate(sp.expand(g(X)),(e,a,b)) for X,a,b in arcs)
    A=sp.simplify(I(pi_*(x**2-3*e**2))); B=sp.simplify(I(pi_*(x**2-e**2))); L=sp.simplify(J(lambda X:(X*(X**2-3*e**2))**2)*2/r3); P=sp.simplify(r3/12*L); P2=P; A2=9*A-8*B
    z=lambda X:X**2-3*e**2; D=sp.simplify(J(lambda X:z(X)**2*(sp.diff(z(X),e)/2+4*e)**2)/16); att=J(lambda X:z(X)**2); ate=2*J(lambda X:z(X)**2*e)
    print('v =',v,': (P-A)\'\'-9(P-A) =',sp.simplify((P2-A2)-9*(P-A)),'; P-A-(3.1) =',sp.simplify(P-A-D),'; quotient a_te^2/|a_tt|/(P-A) = %.4f'%float(ate**2/att/D),'; P(q), A(q) = %.5f, %.5f'%(float(P),float(A)))
