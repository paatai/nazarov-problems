# Curated by Paata Ivanisvili
# Hostile audit of constructor_A16.md: exact end-to-end test of (2.2) for ONE convex body with an independent formula for its sections.
# L = {x : x_max <= 1} = {1-4 rho : rho a 4x4 density matrix} (a convex body in R^15, not centrally symmetric, all normals singular).
# If rho is uniformly distributed, its diagonal is Dirichlet(4,4,4,4) (rho=GG*/tr GG*, G a 4x4 complex Gaussian matrix). So <x,u>=-4 sum u_i p_i, and the
# density of sum u_i p_i is the B-spline 15*[u1^4,u2^4,u3^4,u4^4](.-x)_+^14 (Curry-Schoenberg): a formula that does not use (1.1), f, or Psi.
import sympy as sp
R=sp.Rational; s,y,z,t,e=sp.symbols('s y z tau e')
a,b,c=sp.symbols('a b c')
# --- left side: Taylor coefficients at (s,y)=0 of W(s,y)=p_{u0}(0)-p_{u0}(tau s), u0=(1+s,-s+y,-s-y,-1+s); near x=0 only the residue at z=1+s counts (up to order 6)
def q(x):
    F=(z-x)**14*(z+s-y)**(-4)*(z+s+y)**(-4)*(z+1-s)**(-4)
    return 15*sp.diff(F,z,3).subs(z,1+s)/6
def ser(expr,n):                          # Taylor polynomial in (s,y) up to total degree n
    f=expr.subs({s:e*s,y:e*y},simultaneous=True); out=0
    for k in range(n+1): out+=sp.expand(sp.simplify(sp.diff(f,e,k).subs(e,0))/sp.factorial(k))
    return sp.expand(out)
W=ser(sp.together(q(sp.Integer(0))-q(-t*s/4))/4,4)          # density of <x,u0> at T is (1/4) q(-T/4)
P=sp.Poly(W,s,y); print("W =",sp.factor(W))
# w(u)=A(u,0)-A(u,tau s)=Vol*|u0| W , |u0|=sqrt2 (1+2s^2+y^2)^(1/2), S=s/|u0|, Y=y/|u0| ; expand in S,Y: s^i y^j |u0| = S^i Y^j |u0|^{1+i+j}
w={}; rest=W
for d in range(5):
    for i in range(d+1):
        j=d-i; co=sp.Poly(rest,s,y).coeff_monomial(s**i*y**j) if rest!=0 else 0
        w[(i,j)]=sp.sqrt(2)**(1+i+j)*co                                       # since |u0| W = sum w_ij S^i Y^j  <=> W = sum w_ij s^i y^j |u0|^{-1-i-j}
        if co!=0: rest=sp.expand(rest-co*s**i*y**j*ser((1+2*s**2+y**2)**R(-1-i-j,2),4)); rest=sum(cc*s**m[0]*y**m[1] for m,cc in sp.Poly(rest,s,y).terms() if sum(m)<=4)
l0=R(1425,2)*w[(0,0)]-51*w[(2,0)]-57*w[(0,2)]+3*w[(4,0)]-3*w[(2,2)]+15*w[(0,4)]
left=sp.expand(sp.nsimplify(sp.simplify(l0)))
# --- right side: (1/sqrt2) * int_L Lap Psi_tau / Vol(L), integrals over the chamber part of L (a simplex in the gap coordinates), weight pi^2
G=sp.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]]); g=(a,b,c); D=(a+b)*(b+c)*(a+b+c); pi=a*b*c*D
Psi=(24*t*(a-c)*(2*a*b+a*c+2*b**2+2*b*c)+12*t**2*(a**2+c**2+3*a*c+6*b*(a+b+c))+12*t**3*(a-c)+3*t**4)/D
Lap=lambda h: sp.expand(sum(G[i,j]*sp.diff(h,g[i],g[j]) for i in range(3) for j in range(3)))
V=[(0,0,0),(R(4,3),0,0),(0,2,0),(0,0,4)]
def simplex_mean(poly):
    q_=sp.Poly(sp.expand(poly),a,b,c); r=0
    for (i,j,k),co in q_.terms():          # monomials on the simplex with vertices 0, v1 e1, v2 e2, v3 e3 : Dirichlet moments
        r+=co*V[1][0]**i*V[2][1]**j*V[3][2]**k*sp.factorial(3)*sp.factorial(i)*sp.factorial(j)*sp.factorial(k)/sp.factorial(3+i+j+k)
    return r
num=simplex_mean(pi*Lap(sp.expand(sp.cancel(pi*Psi)))); den=simplex_mean(pi**2)
right=sp.expand(num/den/sp.sqrt(2))
print("left  l0(A(u,0)-A(u,tau s))/Vol =",left); print("right (1/sqrt2) int_L Lap Psi_tau/Vol =",right); print("equal:",sp.simplify(left-right)==0)
# --- first formula of (2.2): d_t^2 A(q,0) = -12 sqrt2 int 1/D
T=sp.symbols('T'); q2=sp.diff(q(-T/4).subs({s:0,y:0}),T,2).subs(T,0)/4; Att=sp.sqrt(2)*2*q2       # A(q,t)=Vol*sqrt2*p_{u0}(sqrt2 t)
print("d_t^2 A(q,0)/Vol =",sp.nsimplify(sp.simplify(Att))," ; -12 sqrt2 mean(1/D) =",sp.nsimplify(-12*sp.sqrt(2)*simplex_mean(sp.cancel(pi**2/D))/den))
