# Curated by Paata Ivanisvili
# core inequality behind Q1(a) for radial tail functions in high dimension n (Laguerre expansions), p = 6, 8
import numpy as np
from scipy.special import roots_genlaguerre
from scipy.optimize import minimize
def basis(K,al,x):    # orthonormal Laguerre polynomials for the law Gamma(al+1), values and derivatives
    P=[np.ones_like(x)]; dP=[np.zeros_like(x)]
    b=lambda k:np.sqrt(k*(k+al))
    P.append(-(x-(al+1))/b(1)); dP.append(-np.ones_like(x)/b(1))
    for k in range(1,K):
        P.append((-(x-(2*k+al+1))*P[k]-b(k)*P[k-1])/b(k+1)); dP.append((-P[k]-(x-(2*k+al+1))*dP[k]-b(k)*dP[k-1])/b(k+1))
    return np.array(P[:K+1]),np.array(dP[:K+1])
rng=np.random.default_rng(1)
for n in (6,40,300):
    al=n/2-1; tau,w=roots_genlaguerre(90,al) if n<=40 else (None,None)
    if tau is None:   # Golub-Welsch, normalised
        N=90; k=np.arange(N); J=np.diag(2*k+al+1)+np.diag(np.sqrt(k[1:]*(k[1:]+al)),1)+np.diag(np.sqrt(k[1:]*(k[1:]+al)),-1); tau,V=np.linalg.eigh(J); w=V[0]**2
    w=w/w.sum(); Kd=8
    for p,m,lam in ((6,1,2.0),(8,2,2.0)):
        q=p/2; r=q**(1/(m+1)); Lam=sum(lam**j*(q-r**j) for j in range(m+1))
        for k0 in (2,6):
            Kmax=k0+Kd; P,dP=basis(2*Kmax,al,tau); d=2*k0; row=[]
            for T in (0.02,0.1,0.5):
                L=np.log(np.e/T); rhs=d*(1-np.exp(-2*T))**(1/L); mult=np.exp(-2*T*np.arange(2*Kmax+1))
                def Q(a):
                    u=a @ P[k0:Kmax+1]; du=a @ dP[k0:Kmax+1]
                    cg=mult*(P @ (w*u*u)); cG=mult*(P @ (w*2*tau*du*du)); g=cg @ P; G=cG @ P; dg=cg @ dP
                    ok=g>1e-10*(np.abs(cg) @ np.abs(P)); g=np.where(ok,g,1.0); mm=np.where(ok,w*np.where(ok,g,0.0)**q,0.0); mm/=mm.sum(); return (mm @ (G/g)+(1+L)/2*Lam*(mm @ (2*tau*np.where(ok,dg/g,0.0)**2)))/rhs
                e=np.zeros(Kd+1); e[0]=1; best=Q(e)
                for tr in range(8):
                    a0=rng.normal(size=Kd+1)*rng.choice([.5,.8,1.0])**np.arange(Kd+1)
                    res=minimize(lambda a:Q(a/np.linalg.norm(a)),a0,method='BFGS',options=dict(maxiter=300)); best=min(best,res.fun)
                row.append((T,round(float(Q(e)),2),round(float(best),2)))
            print(f"n={n} p={p} m={m} lambda={lam} d={d}: (T, lowest level alone, optimised) {row}",flush=True)
