# Curated by Paata Ivanisvili.
# Exact counterexamples to (1D_p), p=4 and p=6 (rational arithmetic).  R_p(f)=E f^{p-1} Lf/E f^p.
# p=4, degrees 4..6: f=4 L_2(s)+L_3(s), s=(x^2+y^2)/2 (E s^j=j!), against all g=a He_4+b He_5+c He_6.
# p=6, degrees 2..4: f=L_1(s)+beta L_2(s) against all g=a He_2+b He_3+c He_4.
# Certificate for one variable: G=E g^{p-1}(Lg-rho g) is a polynomial in b^2 whose coefficients are positive definite binary forms in (a,c).
import sympy as sp
s,x,a,b,c,X,Y=sp.symbols('s x a b c X Y')
Lag=lambda k: sum(sp.Rational((-1)**j*sp.binomial(k,j),sp.factorial(j))*s**j for j in range(k+1))
def Es(P): return sum(co*sp.factorial(m[0]) for m,co in sp.Poly(sp.expand(P),s).terms())
def Eg(P): return sp.expand(sum(co*(sp.factorial2(m[0]-1) if m[0]>0 else 1) for m,co in sp.Poly(sp.expand(P),x).terms() if m[0]%2==0))
lap=lambda u: sp.diff(u,X,2)+sp.diff(u,Y,2)
for k in (1,2,3):
    u=sp.expand(Lag(k).subs(s,(X**2+Y**2)/2)); assert sp.expand(-lap(u)+X*sp.diff(u,X)+Y*sp.diff(u,Y)-2*k*u)==0
print("L L_k(|x|^2/2) = 2k L_k(|x|^2/2) in the plane: checked for k=1,2,3")
He=[sp.Integer(1),x]
for n in range(1,7): He.append(sp.expand(x*He[n]-n*He[n-1]))
def posdef(F):   # binary form in (a,c) positive definite?
    F=sp.expand(F)
    if F.free_symbols==set(): return F>0
    q=sp.Poly(F.subs(c,1),a); return q.eval(0)>0 and F.subs({a:1,c:0})>0 and q.count_roots()==0
def case(p,k,c1,c2,rho):
    f=c1*Lag(k)+c2*Lag(k+1); R=Es(f**(p-1)*(2*k*c1*Lag(k)+2*(k+1)*c2*Lag(k+1)))/Es(f**p); d=2*k
    print("p=%d, degrees %d..%d: f = %s, as a function of s: %s;  E f^p = %s;  R_p(f) = %s = %.6f"%(p,d,d+2,"%s*L_%d+%s*L_%d"%(c1,k,c2,k+1),sp.factor(f),Es(f**p),R,float(R)))
    g=a*He[d]+b*He[d+1]+c*He[d+2]; Lg=d*a*He[d]+(d+1)*b*He[d+1]+(d+2)*c*He[d+2]
    G=sp.Poly(sp.expand(Eg(sp.expand(g**(p-1))*Lg)-rho*Eg(sp.expand(g**p))),b); T=dict((m[0],co) for m,co in G.terms())
    print("   one variable, rho = %s = %.6f: powers of b: %s; all coefficient forms positive definite: %s; rho > R_p(f): %s"%(rho,float(rho),sorted(T),all(posdef(v) for v in T.values()),bool(rho>R)))
    return T
T=case(4,2,4,1,sp.Rational(41,12))
u=sp.symbols('u')
print("   b^0 form with c = u*a/24:",sp.factor(sp.expand(T[0].subs(c,u*a/24)))); print("   b^2 form:",sp.factor(sp.expand(T[2].subs(c,u*a/24)))); print("   b^4:",T[4])
best=min((Es((q*Lag(1)+r*Lag(2))**5*(2*q*Lag(1)+4*r*Lag(2)))/Es((q*Lag(1)+r*Lag(2))**6),q,r) for q in range(1,13) for r in range(1,q+1)); print("best small coefficients for p=6:",best,float(best[0]))
case(6,1,best[1],best[2],sp.Rational(79,50))
