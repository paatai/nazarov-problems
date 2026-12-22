"""Exact checks (computer algebra), written from the statements only:
(1) Lemma 1: p, q from the relations (1.1) for the 8-periodic pattern, the two characteristic polynomials, the gap at -sqrt2 for the families (A), (B);
(2) Lemma 2: F, Pi, H for the 3-periodic family, the coefficient 72 of b^2c^4, and the Taylor expansions for e=-2bc^2 up to degree 10;
(3) the identity behind sigma_m = z^{-m}(Phi_{2m}+Phi*_{2m}) (Lemma 3, Step 1) for an arbitrary solution of the recursion."""
import sympy as sp
E,u,v,b,c,e,t=sp.symbols('E u v b c e t'); R=sp.Rational; r2=sp.sqrt(2)
def jac(a,m):                       # p_m^2, q_m from (1.1), indices of a modulo its length
    n=len(a); A=lambda i:a[i%n]; return (1-A(2*m-3))*(1-A(2*m-2)**2)*(1+A(2*m-1)), (1-A(2*m-1))*A(2*m)-(1+A(2*m-1))*A(2*m-2)
print("== Lemma 1")
a=[u,v,0,-v,-u,-v,0,v]; P2=[sp.factor(jac(a,m)[0]) for m in range(4)]; Q=[sp.expand(jac(a,m)[1]) for m in range(4)]; print(P2,Q)
def F4(E):                          # det(E-M(kappa)) = F(E) - 2 Pi cos(kappa) for period 4
    q0,q1,q2,q3=[E-x for x in Q]; p0,p1,p2,p3=P2
    return sp.expand(q0*q1*q2*q3-p1*q2*q3-p2*q0*q3-p3*q0*q1-p0*q1*q2+p1*p3+p0*p2)
Pi=sp.simplify((1+v)*(1-v)*(1-u**2)*(1-v**2)); assert sp.expand(Pi**2-sp.prod(P2))==0
Q1=E**2-2*v*(1-u)*E-2*(1+u)+2*v**2*(1-u); Q2=E**2+2*v*(1+u)*E-2*(1-u)+2*v**2*(1+u)
print("periodic:",sp.expand(F4(E)-2*Pi-(E-2)*(E+2)*(E+2*u*v)**2)==0," antiperiodic:",sp.expand(F4(E)+2*Pi-Q1*Q2)==0)
s1=sp.sqrt((1+u)*(2-v**2*(1-u))); s2=sp.sqrt((1-u)*(2-v**2*(1+u)))
for nm,U,V in (("(A)",2*c,r2*c),("(B)",2*c-c**3,r2*(c+c**3/2))):
    print(nm,"gap at -sqrt2 =",sp.series((2*v-(s1-s2)).subs({u:U,v:V}),c,0,9)," | gap at sqrt2 =",sp.series((2*v+(s1-s2)).subs({u:U,v:V}),c,0,3))
print("== Lemma 2")
A6=[b+2*c*sp.cos(sp.pi*n/3)+2*e*sp.cos(2*sp.pi*n/3) for n in range(6)]
p=[sp.expand(jac(A6,m)[0]) for m in range(3)]; q=[sp.expand(jac(A6,m)[1]) for m in range(3)]
F=sp.expand((E-q[0])*(E-q[1])*(E-q[2])-p[1]*(E-q[2])-p[2]*(E-q[0])-p[0]*(E-q[1])); f=sp.Poly(F,E).all_coeffs(); Pi2=sp.expand(p[0]*p[1]*p[2])
B,C=b**2,c**2
print("F(e=0) as printed:",sp.expand(F.subs(e,0)-(E**3+6*(B+C)*E**2+3*(B-C+1)*(3*B-3*C-1)*E+2*(B**3-6*B**2*C+6*B**2+9*B*C**2-18*B*C-3*B-4*C**3-12*C)))==0,
      " Pi^2(e=0):",sp.expand(Pi2.subs(e,0)-(1-(b+c)**2)**2*(1-(b-c)**2)**2*(1-(b+2*c)**2)*(1-(b-2*c)**2))==0)
def ser(x,n=11): return sp.expand(sp.series(x,t,0,n).removeO())
def H(ev,n):
    S={b:t*b,c:t*c}; g=[sp.expand(x.subs(e,ev).subs(S,simultaneous=True)) for x in f]; pp=sp.expand(Pi2.subs(e,ev).subs(S,simultaneous=True))
    disc=sp.expand(g[1]**2-3*g[2]); rt=ser(sp.sqrt(sp.expand(disc)/9),n)*3; Pi_=ser(sp.sqrt(pp),n)
    Es=sp.expand((-g[1]-rt)/3); E1=sp.expand((-g[1]+rt)/3); fe=lambda x: sp.expand(((x+g[1])*x+g[2])*x+g[3])
    tr=lambda x: sum(sp.expand(x).coeff(t,k)*t**k for k in range(n))
    def root(x0,sg):
        x=sp.Integer(x0)
        for _ in range(5): x=tr(x-tr(tr(fe(x)-sg*2*Pi_)*ser(1/tr(3*x**2+2*g[1]*x+g[2]),n)))
        return sp.expand(x)
    return tr(fe(Es)/2-Pi_),tr(-fe(E1)/2-Pi_),tr(E1),root(2,1),root(-2,-1)
h0=H(sp.Integer(0),7); print("e=0: H =",sp.factor(h0[0].subs(t,1)),"+O(7)")
h=H(-2*b*c**2,11); one={t:1}
print("e=-2bc^2: H   =",sp.factor(h[0].subs(one))); print("  H_1-printed =",sp.expand(h[1].subs(one)-(18*c**2+12*c**2*(3*b**2-c**2)-2*c**2*(3*b**2-c**2)*(9*b**2+5*c**2)+48*b**2*c**4*(2*b**2-c**2)+24*b**2*c**4*(4*b**4+24*b**2*c**2-5*c**4))))
print("  E_1-1       =",sp.expand(h[2].subs(one)-1).as_ordered_terms()[-3:]," lowest order:",sp.expand((h[2]-1).coeff(t,2)))
print("  E_+-2-printed=",sp.expand(h[3].subs(one)-2-(-4*b**2+16*b**2*c**2+16*b**4*c**2+16*b**4*c**2*(b**2-6*c**2)+16*b**4*c**2*(b**4-16*b**2*c**2+10*c**4))))
print("  E_-+2-printed=",sp.expand(h[4].subs(one)+2-(R(16,9)*c**6-R(16,27)*c**6*(39*b**2-10*c**2)+R(16,81)*c**6*(270*b**4-420*b**2*c**2+91*c**4))))
print("== Lemma 3, Step 1")
z,x,y=sp.symbols('z x y'); al=sp.symbols('a0:4')    # Phi_{2m-2}=x, Phi*_{2m-2}=y ; a0..a3 = alpha_{2m-2},..,alpha_{2m+1} ; w = alpha_{2m-3} cancels
st=lambda X,Y,a:(z*X-a*Y,Y-a*z*X); pts=[(x,y)]
for a_ in al: pts.append(st(*pts[-1],a_))
sg=[pts[0][0]+pts[0][1],(pts[2][0]+pts[2][1])/z,(pts[4][0]+pts[4][1])/z**2]; qm=(1-al[1])*al[2]-(1+al[1])*al[0]
print("three-term relation:",sp.simplify((z+1/z)*sg[1]-(1-al[1])/(1-al[3])*sg[2]-qm*sg[1]-(1-al[1]**2)*(1-al[0]**2)*sg[0])==0)
