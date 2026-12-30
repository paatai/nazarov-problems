# Curated by Paata Ivanisvili
# core inequality behind Theorem Q1(a): for f in T_d, u = P_t f, g = P_T|u|^2, mean with density g^q
#   Q := E theta + (1+L)/2 * Lam * E|grad log g|^2 >= d (1-e^{-2T})^{1/L},  Lam = sum_j lambda^j (q - r^j)
import numpy as np, sys
from numpy.polynomial.hermite_e import hermegauss
from scipy.optimize import minimize
from math import factorial
Nq=160; x,w=hermegauss(Nq); w=w/w.sum(); y,wy=hermegauss(80); wy=wy/wy.sum()
def hn(D,x):   # normalised Hermite functions up to D
    H=[np.ones_like(x),x]
    for k in range(1,D): H.append((x*H[k]-np.sqrt(k)*H[k-1])/np.sqrt(k+1))
    return np.array(H[:D+1])
def make(d,D,T):
    s=np.sqrt(1-np.exp(-2*T)); pts=np.exp(-T)*x[:,None]+s*y[None,:]
    H=hn(D,pts); k=np.arange(D+1); dH=np.zeros_like(H); dH[1:]=np.sqrt(k[1:])[:,None,None]*H[:-1]
    return H[d:],dH[d:]
def Q(a,H,dH,T,q,L,Lam,nv):
    a=a.reshape(nv,-1); u=np.tensordot(a,H,(1,0)); du=np.tensordot(a,dH,(1,0))
    g=((u**2).sum(0)) @ wy; G=((du**2).sum(0)) @ wy; dg=np.exp(-T)*(2*(u*du).sum(0)) @ wy
    m=w*g**q; m=m/m.sum(); return m @ (G/g)+(1+L)/2*Lam*(m @ (dg/g)**2)
rng=np.random.default_rng(0)
for p,m,lam in ((6,1,1.0),(6,1,5.0),(8,2,1.0),(10,2,1.0)):
    q=p/2; r=q**(1/(m+1)); Lam=sum(lam**j*(q-r**j) for j in range(m+1))
    for d in (4,12):
        row=[]
        for T in (0.02,0.1,0.5):
            D=d+10; H,dH=make(d,D,T); L=np.log(np.e/T) if T<1 else 1.0
            rhs=d*(1-np.exp(-2*T))**(1/L)
            herm=Q(np.eye(1,D-d+1),H,dH,T,q,L,Lam,1)/rhs
            best=9e9
            for nv in (1,2):
                for tr in range(4):
                    a0=rng.normal(size=nv*(D-d+1))*np.tile(0.8**np.arange(D-d+1),nv)
                    res=minimize(lambda a:Q(a/np.linalg.norm(a),H,dH,T,q,L,Lam,nv)/rhs,a0,method='BFGS',options=dict(maxiter=150))
                    best=min(best,res.fun)
            row.append((T,round(herm,2),round(best,2)))
        print(f"p={p} m={m} lambda={lam} d={d}: (T, Q/rhs for H_d, optimised combination) {row}",flush=True)
