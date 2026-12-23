# Curated by Paata Ivanisvili
# Section 8: polynomial identities in the plane of diagonal matrices (symbolic). Evidence only; no proof in the paper uses it.
# symbolic check of the formulas of the section on R^8
import sympy as sp
x,y,p,r,nu1,nu2,t,eps=sp.symbols('xi eta p r nu1 nu2 t eps',real=True)
N=x**2-3*y**2; Pi=x*N/sp.sqrt(2)
l=[x/sp.sqrt(2)-y/sp.sqrt(6),2*y/sp.sqrt(6),-x/sp.sqrt(2)-y/sp.sqrt(6)]
print("Pi:",sp.simplify((l[0]-l[1])*(l[1]-l[2])*(l[0]-l[2])-Pi), "Pi(u_eps):",sp.simplify(sp.expand_trig(Pi.subs({x:sp.cos(eps),y:sp.sin(eps)})-sp.cos(3*eps)/sp.sqrt(2))))
# <q,wx>, <q',wx> for the three chambers with <q,.> > 0 : (l1,l2,l3)+, (l2,l1,l3)-, (l1,l3,l2)-
q=lambda a: (a[0]-a[2])/sp.sqrt(2); q1=lambda a: (-a[0]+2*a[1]-a[2])/sp.sqrt(6)
imgs=[([l[0],l[1],l[2]],1),([l[1],l[0],l[2]],-1),([l[0],l[2],l[1]],-1)]
br=lambda f: sp.expand(sum(s*f(q(a),q1(a)) for a,s in imgs))
print("1:",br(lambda a,b:sp.Integer(1)),"| y^2:",sp.factor(br(lambda a,b:a*a)),"| z^2-y^2:",sp.factor(br(lambda a,b:b*b-a*a)),"| z:",sp.factor(br(lambda a,b:b)),"| y:",sp.factor(br(lambda a,b:a)))
# P_K : sum over all six w of sgn h(<u,w nu>), h=|y|^3 y ; second derivative kernel 12y|y|z^2-4y|y|^3 ; both odd in y -> images with y<0 give the same contribution
S0=sp.factor(2*br(lambda a,b:a**4)); S2=sp.factor(2*br(lambda a,b:12*a**2*b**2-4*a**4)); print("S0/Pi:",sp.factor(sp.simplify(S0/Pi)),"  S2/Pi:",sp.simplify(S2/Pi))
# (3.3): div identity
A=sp.expand(sp.diff(N**2*(7*x**2-3*y**2),x)+sp.diff(6*N**2*x*y,y)); print("div:",sp.factor(A))
w=x*nu2-y*nu1; print("integrand:",sp.expand(x**2*(7*nu1**2+3*nu2**2)-3*w**2-nu1*((7*x**2-3*y**2)*nu1+6*x*y*nu2)))
print("d(Pi^2)/dxi:",sp.factor(sp.diff(Pi**2,x)),"; 3 sqrt2 Pi (xi^2-eta^2):",sp.simplify(sp.diff(Pi**2,x)-3*sp.sqrt(2)*Pi*(x**2-y**2)))
print("div N^2(-eta,xi):",sp.factor(sp.diff(-N**2*y,x)+sp.diff(N**2*x,y)),"; d N^2/dxi:",sp.factor(sp.diff(N**2,x)))
