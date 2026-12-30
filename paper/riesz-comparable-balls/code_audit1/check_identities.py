# Curated by Paata Ivanisvili
# Numerical checks for paper/riesz-comparable-balls (paper audit 1): identities and inequalities used in Sections 2, 6, 9, 11.
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(0)
# (1) Lemma 2.3 for random points and fields (without the diagonal both sides are not defined: use the smeared kernels e^{-lam|z|^2} integrated over lam in [0,Lam])
def lem23(d,s,n=14):
    x=rng.normal(size=(n,d)); a=rng.normal(size=(n,d)); m=rng.random(n)
    lam=np.exp(np.linspace(-12,6,1500)); w=np.gradient(np.log(lam)) # dlam/lam
    z=x[:,None]-x[None]; r2=(z**2).sum(-1); P=np.einsum('id,ijd->ij',a,z)*np.einsum('jd,ijd->ij',a,z); Q=a @ a.T; M=np.outer(m,m)
    val=sum(w[k]*lam[k]**((s-1)/2)*(np.exp(-lam[k]*r2)*(Q-2*lam[k]*P)*M).sum() for k in range(len(lam)))
    return val
print('Lemma 2.3: smallest value (must be >= 0):',min(lem23(d,s) for d,s in [(2,1.5),(3,1.3),(3,2.7),(4,2.0),(5,3.5)] for _ in range(12)))
# (2) identity in Lemma 11.8, Step 2, and D^2 Phi : sigma
def st2(n,d):
    y,zz,x0=rng.normal(size=(3,d)); e=rng.normal(size=d); e/=np.linalg.norm(e)
    al=rng.normal(size=4)
    Psi=lambda q: al[0]+al[1]*q**2+al[2]*q**3*np.exp(-q); h=1e-5
    dPsi=lambda q:(Psi(q+h)-Psi(q-h))/(2*h)
    Phi=lambda u:Psi(np.linalg.norm(u-x0)); g=lambda u:dPsi(np.linalg.norm(u-x0))*(u-x0)/np.linalg.norm(u-x0); w=lambda u:e @ (u-x0)
    X=lambda u:w(u)*g(u); X2=lambda u:Phi(u)*e; dlt=y-zz; r=np.linalg.norm(dlt)
    L=dlt @ (X(y)-X(zz)-X2(y)+X2(zz))/r**(n+1)
    R=((w(y)+w(zz))/2*dlt @ (g(y)-g(zz))+(w(y)-w(zz))*(0.5*dlt @ (g(y)+g(zz))-(Phi(y)-Phi(zz))))/r**(n+1)
    S=rng.normal(size=(d,d)); S=S @ S.T; q=np.linalg.norm(y-x0); yh=(y-x0)/q; P1=dPsi(q); P2=(dPsi(q+1e-4)-dPsi(q-1e-4))/2e-4
    H=P2*np.outer(yh,yh)+P1/q*(np.eye(d)-np.outer(yh,yh)); p=np.trace(S); Del=p/(n-1)-yh @ S @ yh
    return abs(L-R),abs((H*S).sum()-(p*(P2+(n-2)/q*P1)/(n-1)-(P2-P1/q)*Del))
print('Lemma 11.8, Step 2: max errors',np.max([st2(n,d) for n,d in [(2,3),(2,4),(3,5),(4,7)] for _ in range(50)],axis=0))
# (3) identity in Lemmas 9.5, 11.11
e=0
for _ in range(100):
    a,b=rng.normal(size=(2,3)); p,q=rng.random(2); e=max(e,abs((a-b) @ (p*p*a-q*q*b)-(np.sum((p*a-q*b)**2)-(p-q)**2*a @ b)))
print('identity in Lemma 9.5: max error',e)
# (4) Lemma 11.10: quotient left/right for random clouds near an (n-1)-plane (must stay bounded)
def lem1110(n,d,th,N=900):
    x=rng.uniform(-1,1,size=(N,d)); x[:,n-1:]*=th
    z=x[:,None]-x[None]; r2=(z**2).sum(-1); np.fill_diagonal(r2,np.inf); perp=(z[:,:,n-1:]**2).sum(-1)
    R=(perp/r2**((n+1)/2)).sum(); return max(u**(1-n)*(np.exp(-r2/(2*u*u))).sum()/R for u in (0.5,1,2))
print('Lemma 11.10: quotients',[(n,d,th,round(lem1110(n,d,th),2)) for n,d in [(2,3),(3,4),(3,5)] for th in (0.05,0.1,0.3)])
# (5) div_W K >= 0, (4.2)
m=min((n+1)/np.linalg.norm(z)**(n+1)-(n+1)*np.sum(z[:n+1]**2)/np.linalg.norm(z)**(n+3) for n,d in [(2,4),(3,6)] for z in rng.normal(size=(200,d))); print('(4.2): minimum',m)
