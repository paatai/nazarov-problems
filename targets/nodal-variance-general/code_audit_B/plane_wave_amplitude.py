"""Theorem 6(b), (i)-(ii): mean number of nodal components on T^2 of sqrt(1-s) g_L + sqrt(s) T cos(L x_1) for fixed T (g_L smooth cut-off).
Printed: e_L(T)/L^2 for several T; for large T only about 2L strips remain, so the limit T -> infinity is 2/L -> 0 (the strips are the
components crossing the cube boundaries in the proof).  Then the variance of the mixture over T
(T^2/2 exponential) divided by L^4 from these conditional means."""
import numpy as np
from scipy.ndimage import label
rng=np.random.default_rng(3)
def comps(P):
    out=0
    for A,S in ((P,np.array([[0,1,0],[1,1,1],[0,1,0]])),(~P,np.ones((3,3)))):
        L,k=label(A,S); par=list(range(k+1))
        def f(a):
            while par[a]!=a: par[a]=par[par[a]]; a=par[a]
            return a
        n=P.shape[0]
        for i in range(n):
            for u,v in ((L[i,-1],L[i,0]),(L[-1,i],L[0,i])):
                if u and v: par[f(u)]=f(v)
            if S.sum()==9:
                for d in (1,-1):
                    for u,v in ((L[i,-1],L[(i+d)%n,0]),(L[-1,i],L[0,(i+d)%n])):
                        if u and v: par[f(u)]=f(v)
        out+=len({f(a) for a in range(1,k+1)})
    return out-1          # nodal domains - 1, equal to N or N-1 on the torus
s=.25; Ts=(0,1,2,3,4,6,8)
for Lw in (16,32,64,128):
    n=16*Lw; k=np.fft.fftfreq(n,1/n); K=np.hypot(k[:,None],k[None,:])/Lw; a=np.where(K<1.5,np.exp(-1/np.maximum(1e-9,1-(K/1.5)**2)),0); a/=np.sqrt((a**2).sum())
    x=2*np.pi*np.arange(n)/n; m=[]
    S={16:24,32:12,64:5,128:2}[Lw]
    for T in Ts:
        c=[]
        for _ in range(S):
            z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); g=np.fft.ifft2(a*z)*n*n
            for h in (g.real,g.imag): c.append(comps(np.sqrt(1-s)*h+np.sqrt(s)*T*np.cos(Lw*x+rng.uniform(0,2*np.pi))[:,None]>0))
        m.append(np.mean(c)/Lw**2)
    t=np.linspace(0,8,801); e=np.interp(t,Ts,m); w=t*np.exp(-t*t/2); w/=w.sum(); print("L=%d e_L(T)/L^2:"%Lw," ".join("T=%d:%.3f"%(T,v) for T,v in zip(Ts,m)),"  Var of the conditional mean / L^4 = %.5f"%((w*e*e).sum()-(w*e).sum()**2),flush=True)
