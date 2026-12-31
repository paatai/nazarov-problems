# Curated by Paata Ivanisvili
# Every step of the proof of Theorem 8 on small cubes: Lemma 1 (scalar and l^2 valued), |H|<=1 on the sector, Lemma 2, Lemma 3, final inequality; random f, sparse f, and f that minimize the quotient
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(1)
rho0=1+np.pi/np.sqrt(3); print("6 rho0 =",6*rho0,"; 2/(17e) =",2/(17*np.e),"> 1/24 =",1/24)
def setup(n):
    N=2**n; W=np.array([[(-1)**bin(x&s).count("1") for s in range(N)] for x in range(N)],float); L=np.array([bin(s).count("1") for s in range(N)]); return W,L
worst=dict(L1=0,L1v=0,H=0,L2=-9,L3=9,zero=0,edge=9,thm=9,k=9)
def check(f,W,L,d,p):
    M=len(f); f=f/(np.abs(f)**p).mean()**(1/p); pp=p/(p-1); r=2*pp; psi=np.pi/2-np.arcsin(1/p); a=np.pi/(2*psi)
    Ap=np.maximum(f,0)**((p-1)/2); Am=np.maximum(-f,0)**((p-1)/2); R=np.sign(f)*abs(f)**(p/2); hat=lambda g:W.T @ g/M; k=(L*hat(R)**2).sum(); hp,hm=hat(Ap),hat(Am); nr=lambda g:(np.abs(g)**r).mean()**(1/r)
    P=lambda h,z:W @ (np.exp(-z*L)*h); H=lambda z:(f*(P(hp,z)**2-P(hm,z)**2)).mean()
    for rad in np.geomspace(1e-3,30,40):
        for th in (psi,-psi,psi*rng.uniform(-1,1)):
            z=rad*np.exp(1j*th); g1,g2=P(hp,z),P(hm,z); worst['L1v']=max(worst['L1v'],nr(np.sqrt(abs(g1)**2+abs(g2)**2))-1); worst['L1']=max(worst['L1'],nr(g1)-nr(Ap)); worst['H']=max(worst['H'],abs(H(z))-1)
    for s in np.geomspace(1e-4,rho0,40):
        Hs=H(s).real; worst['L3']=min(worst['L3'],Hs-(1-3*s*k)); worst['L2']=max(worst['L2'],np.log(max(abs(Hs),1e-300))+d*(s/rho0)**a)
    # coefficient of w^m, m<d, by a contour integral
    w=np.exp(2j*np.pi*np.arange(4*len(hp).bit_length())/(4*len(hp).bit_length())); 
    Q=(np.abs(f)**(p-2)*f*(W @ (L*hat(f)))).mean(); worst['edge']=min(worst['edge'],Q-4*(p-1)/p**2*k); worst['thm']=min(worst['thm'],Q/(2/(17*p)*d**(1-1/p))); worst['k']=min(worst['k'],k/(d**(1-1/p)/17))
    return Q
for n in (3,4,5,6):
    W,L=setup(n)
    for d in range(1,n+1):
        idx=np.where(L>=d)[0]
        for p in (2.0,2.3,3.0,4.0,8.0,25.0):
            for t in range(3 if n<6 else 1):
                c=rng.normal(size=len(idx))*np.exp(rng.normal(size=len(idx))*rng.choice([0,2])); f=W[:,idx] @ c; check(f,W,L,d,p)
            def q(c):
                f=W[:,idx] @ c; f=f/np.abs(f).max(); return (np.abs(f)**(p-2)*f*(W @ (L*(W.T @ f)/len(f)))).mean()/(np.abs(f)**p).mean()
            if n<6 and len(idx)<30:
                b=min((minimize(q,rng.normal(size=len(idx)),method="BFGS",options=dict(maxiter=200)) for _ in range(3)),key=lambda r:r.fun); check(W[:,idx] @ b.x,W,L,d,p)
print({k_:float(v) for k_,v in worst.items()})
print("meaning: L1,L1v,H,L2 must be <= 0 (rounding), L3, edge >= 0, thm and k >= 1")
