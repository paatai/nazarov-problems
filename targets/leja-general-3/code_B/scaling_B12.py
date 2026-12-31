# Curated by Paata Ivanisvili
# Scaling test for Section 1 of constructor_B12.md: size of (Psi-C_2)-Pi-y-(f(k+)+2k-) on the skeleton, states (lam,empty).
import numpy as np, sys
P0=24.0
def run(p,M):
    X=1+P0/p; lX=np.log(X); q0=p*lX; al=2/np.sqrt(p); b=np.cos(al/2)
    th=np.pi*(np.arange(p)+.5)/p; t=2*np.arccos(b*np.cos(th)); site=np.exp(1j*t)
    r=X**(np.arange(M)-M+0.0); r0=r[0]
    def logP(z,lam): # log|P_lam(z)|
        return np.log(np.abs(1-z[:,None]/(r[lam]*site)[None,:])).sum(1)
    angs=np.concatenate([al+(np.pi-al)*np.linspace(0,1,41)**2, t[:p//2]*1.0+0.5*np.diff(t[:p//2+1])])
    js=np.unique(np.linspace(0,M-1,13).astype(int))
    pts=[r[j]*np.exp(1j*angs) for j in js]+[-r0*np.exp(np.linspace(-6,M*lX,160))]
    z=np.concatenate(pts); mu=np.log(np.maximum(np.abs(z),r0)/r0)/lX
    L=np.log(1-z/r0)/lX; Psi0=((q0/2)*(L**2+L)-2*L).real
    cum=np.zeros(z.size); lo=0;hi=0; Dmin=np.inf;Dmax=-np.inf
    want=set(np.unique(np.linspace(0,M-1,9).astype(int)))
    for lam in range(M):
        if lam in want:
            k=mu-lam; kp=np.maximum(k,0); km=np.maximum(-k,0)
            E=Psi0-cum+2*lam-(q0/2)*(kp**2+kp)-2*km
            lo=min(lo,(E/(1+kp/p)).min()); hi=max(hi,(E/(1+kp/p)).max())
            c=r[lam]*site; Lc=np.log(1-c/r0)/lX; Pc=((q0/2)*(Lc**2+Lc)-2*Lc).real
            beta=-2*lam+sum(logP(c,l) for l in range(lam)) if lam else np.zeros(p)
            Dmin=min(Dmin,(Pc-beta).min()); Dmax=max(Dmax,(Pc-beta).max())
        cum+=logP(z,lam)
    return q0,lo,hi,Dmin,Dmax
print("   p    M    q0     min E/p^2  max E/p^2   min E/P   max E/P  (P=p^2 log^2 p)  (D_max-D_min)/p^2")
for p in (32,64,128,256,512):
    M=3*p
    q0,lo,hi,a,bb=run(p,M); PP=p*p*np.log(p)**2
    print("%4d %5d %6.2f %10.4f %10.4f %10.5f %9.5f %28.4f"%(p,M,q0,lo/p**2,hi/p**2,lo/PP,hi/PP,(bb-a)/p**2),flush=True)
