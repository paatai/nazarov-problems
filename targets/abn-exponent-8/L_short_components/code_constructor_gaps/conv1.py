# Curated by Paata Ivanisvili
# limit problem for T = interval: v(s) = max_x u_{S_s}(x), u_S = comb function: harmonic off R minus S, 0 on R minus S, ~|Im z|.  S_s = phi^{-1}(-s,s).
# u' on S = Q(x)/sqrt|prod(x-a_j)(x-b_j)|, Q monic, integral over every component of S = 0.
import numpy as np, sys, time
from conv import comps
CH=np.polynomial.chebyshev.chebgauss(60); LG=np.polynomial.legendre.leggauss(60)
def umax(S):
    M=len(S); a=np.array([x[0] for x in S]); b=np.array([x[1] for x in S]); GX,GW=CH; A=np.zeros((M,M)); r=np.zeros(M); mid=(a+b)/2
    base=lambda x,m: np.prod([x-mid[k] for k in range(M) if k!=m],axis=0) if M>1 else np.ones_like(x)
    for j in range(M):
        x=mid[j]+(b[j]-a[j])/2*GX; oth=np.ones(len(x))
        for k in range(M):
            if k!=j: oth*=np.sqrt(np.abs((x-a[k])*(x-b[k])))
        for m in range(M): A[j,m]=np.sum(GW*base(x,m)/oth)
        r[j]=-np.sum(GW*np.prod([x-mid[k] for k in range(M)],axis=0)/oth)
    q=np.linalg.solve(A,r); Qf=lambda x: np.prod([x-mid[k] for k in range(M)],axis=0)+sum(q[m]*base(x,m) for m in range(M))
    best=0; val=[]
    for j in range(M):
        lo,hi=a[j],b[j]; flo=Qf(np.array([lo]))[0]
        for _ in range(60):
            mi=(lo+hi)/2; fm=Qf(np.array([mi]))[0]
            if fm*flo>0: lo=mi
            else: hi=mi
        z=(lo+hi)/2; t,w=LG; t=(t+1)/2; w=w/2; x=a[j]+(z-a[j])*t*t; dn=np.ones_like(x)
        for k in range(M):
            if k!=j: dn*=np.sqrt(np.abs((x-a[k])*(x-b[k])))
        val.append(abs(np.sum(w*2*np.sqrt(z-a[j])*Qf(x)/(dn*np.sqrt(b[j]-x)))))
    return max(val),val
if __name__=="__main__":
    print("one interval of length 2:",umax([(-1.,1.)])[0],flush=True)
    rng=np.random.default_rng(0); w=[]; T0=time.time(); n=0
    while time.time()-T0<60:
        n+=1; M=rng.integers(1,4); p=np.sort(rng.normal(size=M)); c=np.exp(rng.normal(size=M)*1.5-2); s=np.linspace(.1,4,40); v=np.array([umax(comps(u,c,p))[0] for u in s]); d2=(v[2:]+v[:-2]-2*v[1:-1])/(s[1]-s[0])**2; k=np.argmin(d2); w.append((d2[k],s[k+1],(np.diff(v)/(s[1]-s[0])).max(),np.diff(v/s).min(),c.round(3).tolist(),p.round(3).tolist()))
    w.sort(key=lambda t:t[0]); print("limit problem, T interval,",n,"runs: smallest v'' and largest slope (<= 1), min d(v/s):"); [print("%.4f at s=%.2f, max slope %.4f, %.5f"%t[:4],t[4],t[5]) for t in w[:6]]; print("largest slope overall %.6f, min diff v/s %.6f"%(max(t[2] for t in w),min(t[3] for t in w)))
