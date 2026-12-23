# Curated by Paata Ivanisvili
# Step 3 of Lemma 4: (1) symbolic check of the commutator identity (3.7) and of the factorization of the symbol; (2) scan of the five multiplier bounds, uniform in k,n,xi,d;
# (1b) the first-order form of the equation used in the report (second look at Step 3); (3) control: at an integer kappa the bounds fail; (4) the elementary constants of Lemma 2.2, of Step 2 and of part (a) of the proof of Theorem 1.
import sympy as sp, numpy as np
t,k,d,l,xi,n=sp.symbols('t kappa d lambda xi n'); U,P,ph=[sp.Function(f)(t) for f in ('U','P','phi')]
D=lambda f,c:sp.diff(f,t)+c*f
L=lambda f:D(D(f,k),k)+(d-2)*D(f,k)-l*f                       # -l: the eigenvalue of Delta_theta
Th=L(U)-D(P,k+d-2)                                              # the angular divergence, defined by the equation L U=(dt+kappa+d-2)P+Th
rhs=D(ph*P,k+d-2)-sp.diff(ph,t)*P+ph*Th+sp.diff(2*sp.diff(ph,t)*U,t)-sp.diff(ph,t,2)*U+(2*k+d-2)*sp.diff(ph,t)*U
print('(3.7) identity:',sp.simplify(sp.expand(L(ph*U)-rhs))==0,'  symbol:',sp.expand((sp.I*xi+k)**2+(d-2)*(sp.I*xi+k)-n*(n+d-2)-(sp.I*xi+k-n)*(sp.I*xi+k+n+d-2))==0)
a_,T_=sp.Function('a')(t),sp.Function('T')(t)                     # one component: L a=(dt+kappa+d-2)P-T, T=<Phi_theta,grad Y>; b=(dt+kappa+n+d-2)a-P
R=D(D(a_,k),k)+(d-2)*D(a_,k)-n*(n+d-2)*a_-D(P,k+d-2)+T_; b_=D(a_,k+n+d-2)-P
print('first-order form (dt+kappa-n)b=(n+d-2)P-T:',sp.simplify(sp.expand(D(b_,k-n)-((n+d-2)*P-T_)-R))==0)
def scan(shift):
    best=np.zeros(5)
    for dd in (2,3,4,7,20):
        n0=np.concatenate([np.arange(1,60),np.round(np.geomspace(60,5000,120))])
        x=np.concatenate([[0],np.geomspace(1e-3,1e5,700)])[None,:]
        for kk in np.unique(np.round(np.geomspace(1,3000,60))):
            nn=np.unique(np.concatenate([n0,np.maximum(1,np.arange(kk-3,kk+5))]))[:,None]     # with all n near kappa, where the symbol is smallest
            K=kk+shift; m=np.abs(1j*x+K-nn)*np.abs(1j*x+K+nn+dd-2)
            with np.errstate(divide='ignore'):
                best=np.maximum(best,[np.max(np.abs(1j*x+K+dd-2)/m),np.max(np.sqrt(nn*(nn+dd-2))/m),np.max(x[:,1:]/m[:,1:]),np.max(1/m),np.max((2*K+dd-2)/m)])
    return best
print('suprema of the 5 multipliers (claimed <= 4, 2, 1, 1, 4), kappa in 1/2+Z:',np.round(scan(.5),4))
print('control, kappa an integer:',scan(0.)[:2],' kappa in 1/2+0.4+Z:',np.round(scan(.9),3))
v=np.linspace(1e-6,.25,20001)
print('Lemma 2.2: max((q-1)/v), q=quotient of logs:',np.max((np.log((2+v)/(1-v))/np.log((4-v)/(2+v))-1)/v),'<= 7')
a=np.linspace(1e-9,.01,2001); l2=np.log(2)
print('Step 2: slopes within 3a*lambda:',np.all(1/(1-a/l2)<=1+3*a) , np.all(1/(1+2*a/l2)>=1-3*a))
ok=True; w=0
for r1 in np.linspace(.5,1,400):                                  # rho'=r1*r, r=1
    de=-np.log(r1); len1=np.log((1+v)/(r1-v)); ok&=np.all(len1<=de+4*v+1e-12)
    c=2-v>2*r1+v; s=np.where(c,np.log(np.where(c,(2-v)/(2*r1+v),1)),0.); ok&=np.all(np.where(c,s>=de-2*v-1e-12,de<=2*v+1e-12)); w=max(w,np.max((len1-s)/v))
print('Theorem 1(a): interval lengths ok:',ok,' min log((2-v)/(1+v)) =',np.log(1.75/1.25),'>= 1/3;  sup (first-second)/v =',round(w,3),'<= 6')
