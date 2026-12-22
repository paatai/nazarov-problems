# Curated by Paata Ivanisvili
# Numerical checks of the identities used in constructor_A.md (evidence only; no proof uses them).
import numpy as np
from numpy.polynomial import legendre as Leg
rng=np.random.default_rng(1)
# (1) multipliers of T_s (kernel |<x,u>|^s) on even harmonics: m_k(1) m_k(-4) = -8 pi^2/3
def m(k,s):
    n=k//2; return 4*np.pi*np.prod([s-2*j for j in range(n)])/np.prod([s+2*j+1 for j in range(n+1)])
print("(1) m_k(1) m_k(-4) / (-8 pi^2/3), k=0..20:",np.round([m(k,1)*m(k,-4)/(-8*np.pi**2/3) for k in range(0,21,2)],12))
# (2) int tau x tau b(theta x tau) dtau = (Lap w + w) g - Hess w, w = C b, for a random even b of degree <= 8 (zonal functions about random axes)
def P(k,x): c=np.zeros(k+1); c[k]=1; return Leg.legval(x,c),Leg.legval(x,Leg.legder(c)),Leg.legval(x,Leg.legder(c,2)) if k>1 else 0*x
terms=[(rng.normal(),k,(lambda v:v/np.linalg.norm(v))(rng.normal(size=3))) for k in (0,2,4,6,8) for _ in range(3)]
bfun=lambda u: sum(a*P(k,u@v)[0] for a,k,v in terms)
err=0
for t in range(20):
    th=rng.normal(size=3); th/=np.linalg.norm(th); e=np.linalg.qr(np.c_[th,rng.normal(size=(3,2))])[0]; e1,e2=e[:,1],np.cross(th,e[:,1])
    al=np.arange(64)*2*np.pi/64; tau=np.cos(al)[:,None]*e1+np.sin(al)[:,None]*e2; b=bfun(np.cross(np.broadcast_to(th,tau.shape),tau)); co=np.c_[np.cos(al),np.sin(al)]
    S=np.einsum('i,ij,ik->jk',b,co,co)*2*np.pi/64
    H=np.zeros((2,2)); w=0
    for a,k,v in terms:
        ck=m(k,1)/2; x=th@v; p,dp,ddp=P(k,np.array(x)); q=np.array([v@e1,v@e2]); H+=a*ck*(ddp*np.outer(q,q)-dp*x*np.eye(2)); w+=a*ck*p
    err=max(err,abs(S-((np.trace(H)+w)*np.eye(2)-H)).max())
print("(2) tensor identity, largest error:",err)
# (3) Lemma 3.2: b = C^{-1} w for a bump of size lam at +-x0; I(theta)=int H(tau) b(theta x tau) dtau at distance r, H = cos^{2q}(angle to e)
lam=0.05; ph=lambda t: np.where(t<1,np.exp(-1/np.maximum(1-t,1e-300)),0)      # phi(y)=exp(-1/(1-|y|^2))
c0=-3/(4*np.pi**2)
# C^{-1}w(u) depends only on d=<u,x0>: finite part of int |<x,u>|^{-4} w(x), w zonal: use the zonal expansion in Legendre polynomials
xs,ws=np.polynomial.legendre.leggauss(6000); wz=ph((np.arccos(np.clip(abs(xs),-1,1))/lam)**2)
K=700; coef=np.zeros(K+1); p0=np.ones_like(xs); p1=xs.copy(); coef[0]=0.5*(ws*wz).sum()
for k in range(2,K+1):
    p0,p1=p1,((2*k-1)*xs*p1-(k-1)*p0)/k
    if k%2==0: coef[k]=(2*k+1)/2*(ws*wz*p1).sum()
lc=np.array([1/(m(k,1)/2) if k%2==0 and k<=K else 0 for k in range(0,150)]+[0]*(K+1-150))
# stable multiplier 1/c_k, c_k = 2 pi P_k(0)/(2-k(k+1))
pk0=np.zeros(K+1); pk0[0]=1
for k in range(2,K+1,2): pk0[k]=-pk0[k-2]*(k-1)/k
inv=np.array([(2-k*(k+1))/(2*np.pi*pk0[k]) if k%2==0 else 0 for k in range(K+1)])
bz=lambda d: Leg.legval(d,coef*inv)
print("(3) lam^2 max|b| =",round(lam**2*abs(bz(np.linspace(-1,1,40001))).max(),2))
al=(np.arange(200000)+0.5)*2*np.pi/200000
for q in (0,1,2,3):
    row=[]
    for r in (0.15,0.3,0.6,1.2):
        # theta at distance r from x0, tau at angle al from the direction to x0: <theta x tau, x0> = sin(r) sin(al) up to sign
        for sh in (0.7,): J=(np.cos(al-sh)**(2*q)*bz(np.sin(r)*np.sin(al))).mean()*2*np.pi
        row.append(J*np.sin(r)**4/lam**2)
    print(f"    H = cos^{2*q}(alpha-0.7): r^4/lam^2 * J(r) at r=0.15,0.3,0.6,1.2:",np.round(row,4))
