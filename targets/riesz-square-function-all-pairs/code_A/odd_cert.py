# Curated by Paata Ivanisvili
# class-0 certificates for odd s=2H-1 (H integer): total/(|G_0|^2 Gamma(Delta-H)) as a polynomial in (X,tau,d), X=lambda_l+tau^2
import sympy as sp, itertools, sys
X,tau,d=sp.symbols('X tau d',real=True)
def m(u): return (X+(2*u-1)*(d-1-2*u)+sp.I*tau*(d-4*u))/4
def p(u):
    r=sp.Integer(1)
    for j in range(u): r=r*m(j)
    return sp.expand(r)
def im(z): z=sp.expand(z); return sp.expand((z-z.subs(sp.I,-sp.I))/(2*sp.I))
def cr(n,H):
    # c(n)/Gamma(Delta-H) = Gamma(Delta-n)/(Gamma(n-1) Gamma(Delta-H)) for integers 1<=n<=H ; Delta=(d+2)/2
    if n<=1: return sp.Integer(0)
    De=(d+2)/2
    r=sp.Integer(1)
    for j in range(n,H): r=r*(De-1-j)      # Gamma(De-n)/Gamma(De-H) = prod_{j=n}^{H-1} (De-1-j)
    return sp.expand(r/sp.factorial(n-2))
def E(u,v,H): return sp.expand(cr(u+v,H)*im(sp.conjugate(p(u)).subs(sp.conjugate(X),X).subs(sp.conjugate(tau),tau).subs(sp.conjugate(d),d)*p(v)))
def total(H,coef):
    t=E(0,H,H)
    for (tr,k) in coef.items():
        u,v,w=tr; t+=k*(E(u,v,H)+E(v,w,H)+E(w,u,H))
    return sp.expand(t)
if __name__=="__main__":
    H=int(sys.argv[1])
    trip=[t for t in itertools.combinations_with_replacement(range(H+1),3) if sum(t)==H and len(set(t))==3]
    print('H',H,'distinct triples',trip)
    ks=sp.symbols('k0:%d'%len(trip))
    T=total(H,dict(zip(trip,ks)))
    T=sp.expand(T/tau)
    P=sp.Poly(T,X,tau)
    for mon,c in sorted(P.terms(),key=lambda z:(-z[0][0]-z[0][1])):
        print(mon,sp.factor(c))
