# Curated by Paata Ivanisvili
"""Independent checks for Theorems 2, 3, Proposition 3 (exact or 50-digit arithmetic where it matters).
(1) (S) fails for |x|^d dx on EVERY cone Gamma_eps, for every delta: explicit body and cap.
    n=2, v=e1, w=e2, tube K={(u,1+rho u y): a<=u<=b,|y|<=1}; W(tau)=int_a^tau u (u^2+1)^{d/2} du (rho->0), alpha=2+d.
    violation: W(z)^{1/alpha} < delta W(eta)^{1/alpha}+(1-delta)W(tau)^{1/alpha}, z=delta eta+(1-delta) tau.
(2) the same with a finite rho (exact integral over the body, d=2).
(3) Proposition 3: (log Q)''(tau_1)>0 for N=C_d eps^-2 log^2(1/eps), and (1.1) for the tube fails; also in the first dimension found numerically.
(4) Proposition 1 as a detector: for |x|^d on a narrow cone the bodies of Proposition 1 violate (D) for suitable m, c, eta."""
import mpmath as mp
mp.mp.dps=50
def W(tau,a,d): # int_a^tau u (u^2+1)^(d/2) du
    f=lambda u:(u*u+1)**(mp.mpf(d)/2+1)/(d+2)
    return f(tau)-f(a)
print("(1) (S) for caps, density |x|^d, n=2, rho->0")
for eps in ('0.3','0.05','0.001'):
    for d in (0.5,2,7):
        a=1/mp.tan(mp.mpf(eps)*mp.mpf('0.9')); al=mp.mpf(2+d); out=[]
        for dl in ('0.02','0.5','0.98'):
            dl=mp.mpf(dl); best=None
            for R in range(1,60):
                tau=a*mp.mpf(2)**R; eta=tau/2; z=dl*eta+(1-dl)*tau
                D=(dl*W(eta,a,d)**(1/al)+(1-dl)*W(tau,a,d)**(1/al)-W(z,a,d)**(1/al))/W(tau,a,d)**(1/al)
                if D>0: best=(R,mp.nstr(D,3)); break
            out.append((mp.nstr(dl,3),best))
        print("  eps=%s d=%s: first b=a*2^R with a violation, relative defect: %s"%(eps,d,out))
print("(2) finite rho, d=2, exact: mu(K cap {x1<=tau}) = 2 rho [ (1+rho^2/3) tau^4/4 + tau^2/2 ]_a^tau")
def M2(tau,a,rho): f=lambda t:(1+rho**2/3)*t**4/4+t**2/2; return f(tau)-f(a)
a,b,rho=mp.mpf(6),mp.mpf(200),mp.mpf(1)/1000
print("  constructor's example a=6,b=200,eta=100,delta=1/2: defect/(2rho)^(1/4) =",mp.nstr((M2(100,a,rho)**.25+M2(b,a,rho)**.25)/2-M2(150,a,rho)**.25,6)," max angle:",mp.nstr(mp.atan((1+rho*a)/a),5))
for eps,dl in ((mp.mpf('0.02'),mp.mpf('0.1')),(mp.mpf('0.02'),mp.mpf('0.9'))):
    a=1/mp.tan(eps*mp.mpf('0.8')); b=a*2**12; rho=mp.mpf(1)/10**12; eta=b/2; z=dl*eta+(1-dl)*b
    print("  eps=%s delta=%s: relative defect %s ; angle at the tip %s < eps"%(mp.nstr(eps,3),mp.nstr(dl,3),mp.nstr((dl*M2(eta,a,rho)**.25+(1-dl)*M2(b,a,rho)**.25-M2(z,a,rho)**.25)/M2(b,a,rho)**.25,4),mp.nstr(mp.atan((1+rho*a)/a),5)))
print("(3) Proposition 3")
def tube(N,eps,d,beta):
    L=lambda s: mp.mpf(d)/2*mp.log(1+s*s)+(N-1)*mp.log(1+beta*(s+eps/2)); t1=eps/2; Lt=L(t1)
    pts=[-eps/2]+[t1-eps*mp.mpf(2)**(-j) for j in range(1,12)]+[t1]
    Q=lambda t: mp.quad(lambda s: mp.e**(L(s)-Lt),[p for p in pts if p<t]+[t])
    lam=d*t1/(1+t1**2)+(N-1)*beta/(1+beta*eps); return lam*Q(t1)-1,Q,t1
for d in (1,2,5):
    for eps in ('0.1','0.02','0.005'):
        eps=mp.mpf(eps); lg=mp.log(1/eps); C=1+mp.mpf(256)/d; N=mp.ceil(C*lg**2/eps**2); l0=4*lg/eps; beta=2*l0/(N-1)
        cond=(eps<=mp.e**-1, 64*eps**2*lg**2<d, d<=32/eps**2)
        s,Q,t1=tube(N,eps,d,beta); lam=s
        h=eps/(4*lg)/50; dl=mp.mpf('0.5'); viol=Q(t1-h)**dl*Q(t1)**(1-dl)/Q(t1-dl*h)-1
        print("  d=%d eps=%s N=%s conditions %s: lambda Q e^{-L}-1 = %s ; (1.1) violated by factor 1+%s"%(d,mp.nstr(eps,3),mp.nstr(N,6),cond,mp.nstr(s,4),mp.nstr(viol,3)))
print("(4) Proposition 1 bodies, density |x|^2 in Gamma_eps, n=2; U0,U1 small balls around e1+-t e2 (radius->0): S(t)=(1+(eps(2t-1)*.9)^2) up to a constant")
for eps in (mp.mpf('0.3'),mp.mpf('0.1')):
    S=lambda t:1+(eps*mp.mpf('0.9')*(2*t-1))**2
    for d0 in (mp.mpf('0.5'),):
        res=[]
        for m in (10**3,10**5,10**6,10**7,10**9):
            bestv=-1
            for cc in (30,100,300,1000,3000):
                c=mp.mpf(cc); 
                f=lambda t:S(t)*mp.e**(m*(mp.log1p(c*t/m)-mp.log1p(c/m)))
                eta=mp.mpf('0.05'); z=d0*eta+1-d0
                # integrate near the upper end points with substitution
                def V(T): 
                    pts=sorted(set([mp.mpf(0)]+[T*(1-mp.mpf(2)**(-j)) for j in range(1,16)]+[T])); return mp.quad(f,pts)
                v=d0*mp.log(V(eta))+(1-d0)*mp.log(V(1))-mp.log(V(z)); bestv=max(bestv,v)
            res.append((m,mp.nstr(bestv,3)))
        print("  eps=%s: max over c of log( rhs/lhs ) of (D) for m=...: %s  (positive = (D) violated)"%(mp.nstr(eps,2),res))
