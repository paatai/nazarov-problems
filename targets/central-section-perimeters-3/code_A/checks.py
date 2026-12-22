# Curated by Paata Ivanisvili
# Numerical checks of the identities used in constructor_A.md (evidence only; no proof uses them).
import numpy as np
from numpy.polynomial import legendre as Leg
rng=np.random.default_rng(1)
# (1) multipliers of T_s (kernel |<x,u>|^s) on even harmonics: m_k(1) m_k(-4) = -8 pi^2/3
def m(k,s):
    n=k//2; return 4*np.pi*np.prod([s-2*j for j in range(n)])/np.prod([s+2*j+1 for j in range(n+1)])
print("(1) m_k(1) m_k(-4) / (-8 pi^2/3), k=0..20:",np.round([m(k,1)*m(k,-4)/(-8*np.pi**2/3) for k in range(0,21,2)],12))
# (2) int tau x tau b(theta x tau) dtau = (Lap w + w) g - Hess w, w = C b, for a random even b of degree <= 8
def P(k,x):
    c=np.zeros(k+1); c[k]=1
    return Leg.legval(x,c),Leg.legval(x,Leg.legder(c)) if k else 0*x,Leg.legval(x,Leg.legder(c,2)) if k>1 else 0*x
terms=[(rng.normal(),k,(lambda v:v/np.linalg.norm(v))(rng.normal(size=3))) for k in (0,2,4,6,8) for _ in range(3)]
bfun=lambda u: sum(a*P(k,u@v)[0] for a,k,v in terms)
err=0
for t in range(20):
    th=rng.normal(size=3); th/=np.linalg.norm(th); e1=np.cross(th,rng.normal(size=3)); e1/=np.linalg.norm(e1); e2=np.cross(th,e1)
    al=np.arange(64)*2*np.pi/64; co=np.c_[np.cos(al),np.sin(al)]; tau=co@np.array([e1,e2])
    b=bfun(np.cross(np.broadcast_to(th,tau.shape),tau)); S=np.einsum('i,ij,ik->jk',b,co,co)*2*np.pi/64
    H=np.zeros((2,2)); w=0
    for a,k,v in terms:
        ck=m(k,1)/2; x=th@v; p,dp,ddp=P(k,np.array(x)); q=np.array([v@e1,v@e2]); H+=a*ck*(ddp*np.outer(q,q)-dp*x*np.eye(2)); w+=a*ck*p
    err=max(err,abs(S-((np.trace(H)+w)*np.eye(2)-H)).max())
print("(2) tensor identity, largest error:",err)
# (3) Lemma 3.2: b = C^{-1} w for a Gaussian of width lam at +-x0; J(r) = int H(tau) b(theta x tau) dtau, dist(theta,x0)=r
xs,ws=np.polynomial.legendre.leggauss(3000)
for lam in (0.1,0.05):
    K=int(14/lam)//2*2; wz=np.exp(-(1-xs**2)/lam**2); coef=np.zeros(K+1); p0=np.ones_like(xs); p1=xs.copy(); coef[0]=0.5*(ws*wz).sum()
    pk0=np.zeros(K+1); pk0[0]=1
    for k in range(2,K+1):
        p0,p1=p1,((2*k-1)*xs*p1-(k-1)*p0)/k
        if k%2==0: coef[k]=(2*k+1)/2*(ws*wz*p1).sum(); pk0[k]=-pk0[k-2]*(k-1)/k
    inv=np.array([(2-k*(k+1))/(2*np.pi*pk0[k]) if k%2==0 else 0 for k in range(K+1)])
    bz=lambda d: Leg.legval(d,coef*inv)
    print(f"(3) lam={lam}: lam^2 max|b| =",round(lam**2*abs(bz(np.linspace(-1,1,20001))).max(),2),"  last coefficient",coef[K]*inv[K])
    N=20000; al=(np.arange(N)+0.5)*2*np.pi/N
    for q in (0,1,2,3):
        row=[(np.cos(al-0.7)**(2*q)*bz(np.sin(r)*np.sin(al))).mean()*2*np.pi*np.sin(r)**4/lam**2 for r in (2*lam,4*lam,8*lam,1.0,1.4)]
        print(f"    H = cos^{2*q}(alpha-0.7): sin(r)^4/lam^2 * J(r) at r=2lam,4lam,8lam,1.0,1.4:",np.round(row,4))
