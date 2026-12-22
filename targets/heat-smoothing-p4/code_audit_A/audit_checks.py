# Curated by Paata Ivanisvili.
# Audit A of heat-smoothing-p4/constructor_A.md: numerical checks of the inequalities in Theorem 2 and Proposition 4, exact check of Proposition 3 (evidence only, except Prop. 3).
import numpy as np, itertools, sympy as sp
rng=np.random.default_rng(11)
def cube(n):
    X=np.array(list(itertools.product((1,-1),repeat=n)),float); S=[s for r in range(n+1) for s in itertools.combinations(range(n),r)]
    W=np.array([np.prod(X[:,list(s)],axis=1) if s else np.ones(len(X)) for s in S]); return X,W,np.array([len(s) for s in S])
M=lambda t,b: np.sign(t)*np.abs(t)**b
nm=lambda f,p: np.mean(np.abs(f)**p)**(1/p)
w1=w2=w3=9.; wa=wb=0.; wt=9.
for trial in range(4000):
    n=int(rng.integers(2,7)); X,W,lev=cube(n); p=float(rng.choice([2.2,3,4,6,11])); k=int(rng.integers(1,n+1))
    # (4.1) + Jensen: ||u-T_rho u||_p^p <= 2^{p-1} k t for deg g<=k, ||g||_2=1, u=M_{2/p}(g)
    c=rng.standard_normal(len(lev))*(lev<=k)*(rng.random(len(lev))<rng.random()+.1)
    if not np.any(c): continue
    c/=np.linalg.norm(c); g=c@W; u=M(g,2/p); t=rng.exponential()*.3; uh=W@u/len(u); Tu=(uh*np.exp(-t*lev))@W
    w1=min(w1,2**(p-1)*k*t-np.mean(np.abs(u-Tu)**p))
    # second direction: ||f-M_{2/p}(g)||_p^p <= 2^{p-2} ||H-g||_2^2, and E HNH >= (k+1)||H-g||^2, two-point inequality
    d=int(rng.integers(1,n+1)); a=rng.standard_normal(len(lev))*(lev>=d); f=a@W; f/=nm(f,p); H=M(f,p/2); Hh=W@H/len(H); kk=int(rng.integers(0,n)); g=(Hh*(lev<=kk))@W
    eps=np.mean((H-g)**2); w2=min(w2,2**(p-2)*eps-np.mean(np.abs(f-M(g,2/p))**p)); EH=np.sum(lev*Hh**2); w3=min(w3,EH-(kk+1)*eps)
    fh=W@f/len(f); Nf=(fh*lev)@W; wt=min(wt,np.mean(M(f,p-1)*Nf)-4*(p-1)/p**2*EH)
    # Prop. 4 (a)
    F=f*f; NF=((W@F/len(F))*lev)@W; Gam=0; D4=0
    for i in range(n):
        idx=[np.flatnonzero((X==np.where(np.arange(n)==i,-x,x)).all(1))[0] for x in X] if n<=4 else None
        if idx is None:
            j=2**(n-1-i); ar=np.arange(len(X)); idx=np.where((ar//j)%2==0,ar+j,ar-j)
        Di=(f-f[idx])/2; Gam=Gam+Di**2; D4+=np.mean(Di**4)
    L=np.mean(f**3*Nf); sc=np.mean(np.abs(f**3*Nf)); wa=max(wa,abs(L-.75*np.mean(F*NF)-D4)/sc); wb=max(wb,(np.mean(F*Gam)-L)/sc,(L-3*np.mean(F*Gam))/sc)
print("Theorem 2: smallest slack in ||u-T u||^p <= 2^{p-1}kt: %.2e; in ||f-M(g)||^p <= 2^{p-2}eps: %.2e; in E HNH >= (k+1)eps: %.2e; two-point inequality: %.2e"%(w1,w2,w3,wt))
print("Prop. 4 (a): identity, largest relative error %.1e; both inequalities, largest relative excess %.1e"%(wa,wb))
# Prop. 4 (b) in one and two variables
from numpy.polynomial.hermite_e import hermegauss
x=np.linspace(-14,14,200001); g0=np.exp(-x*x/2); g0/=g0.sum(); err=0
for trial in range(200):
    p=float(rng.choice([2,2.5,3,4,7])); P=np.polynomial.Polynomial(rng.standard_normal(int(rng.integers(2,7)))); f=P(x); f1=P.deriv()(x); f2=P.deriv(2)(x)
    A=(g0*M(f,p-1)*(x*f1-f2)).sum(); B=4*(p-1)/p**2*(g0*(p/2)**2*np.abs(f)**(p-2)*f1**2).sum(); err=max(err,abs(A-B)/abs(B))
print("Prop. 4 (b), one variable, p=2,2.5,3,4,7: largest relative error %.1e"%err)
# Prop. 3 exactly, by Gaussian moments in x and y
X,Y,T=sp.symbols('X Y T'); th=sp.symbols('theta')
mom=lambda k: 0 if k%2 else (sp.factorial2(k-1) if k else 1)
E2=lambda P: sum(co*mom(m[0])*mom(m[1]) for m,co in sp.Poly(sp.expand(P),X,Y).terms()); E1=lambda P: sum(co*mom(m[0]) for m,co in sp.Poly(sp.expand(P),T).terms())
f=Y*(6-X**2-Y**2); Lf=sp.expand(-sp.diff(f,X,2)-sp.diff(f,Y,2)+X*sp.diff(f,X)+Y*sp.diff(f,Y)); print("Prop. 3: Lf =",sp.factor(Lf),"; E f^4 =",E2(f**4),"; E f^3 Lf =",E2(f**3*Lf),"; ratio",sp.Rational(E2(f**3*Lf),E2(f**4)))
C,S,V=sp.symbols('C S V'); q=sp.Poly(sp.expand(f.subs({X:C*T-S*V,Y:S*T+C*V})),V); pr=sp.expand(sum(co*mom(m[0]) for m,co in q.terms())); print("   E[f|U=T]-S(5T-T^3) with C^2=1-S^2:",sp.expand(sp.expand(pr-S*(5*T-T**3)).subs(C**2,1-S**2)))
g=5*T-T**3; Lg=sp.expand(-sp.diff(g,T,2)+T*sp.diff(g,T)); print("   E g^4 =",E1(g**4),"; E g^3 Lg =",E1(g**3*Lg),"; ratio",sp.Rational(E1(g**3*Lg),E1(g**4)))
