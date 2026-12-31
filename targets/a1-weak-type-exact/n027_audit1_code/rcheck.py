# Curated by Paata Ivanisvili
# Second, independent computation of R(u)=r(Q(1-u)) in the variable u (no cancellation near m=Q), and residual test of (2.1).
import numpy as np, sys
def solveR(Q,n=32,ng=60,tol=1e-14):
    kap=1-1/Q; K=int(np.ceil(np.log(tol)/np.log(kap)))
    gx,gw=np.polynomial.legendre.leggauss(ng)
    th=(2*np.arange(n)+1)*np.pi/(2*n); cx=np.cos(th); bw=((-1.0)**np.arange(n))*np.sin(th)
    # on I_k=[kap^(k+1),kap^k] use the variable xi in (-1,1), u=kap^k*(1+kap+ (1-kap)*xi)/2
    vals=[np.zeros(n)]
    def interp(k,xi):
        d=xi[:,None]-cx[None,:]; ex=np.abs(d)<1e-15; d[ex]=1
        w=bw/d; v=(w*vals[k]).sum(1)/w.sum(1)
        for i,j in zip(*np.where(ex)): v[i]=vals[k][j]
        return v
    def full(k):
        u=kap**k*(1+kap+(1-kap)*gx)/2; W=gw*kap**k*(1-kap)/2; return u,W,interp(k,gx)
    G=[full(0)]
    for k in range(K):
        W0=np.concatenate([g[1] for g in G[:k]]) if k else np.zeros(0); R0=np.concatenate([g[2] for g in G[:k]]) if k else np.zeros(0)
        new=np.empty(n)
        for i in range(n):
            xi=cx[i]; # u in I_k; integrate over [u,kap^k] and all I_j, j<k
            x=xi+(1-xi)*(gx+1)/2; w=gw*(1-xi)/2*kap**k*(1-kap)/2; Rp=interp(k,x)
            R=np.concatenate([R0,Rp]); W=np.concatenate([W0,w]); base=interp(k,np.array([xi]))[0]
            lo=base; hi=base+2*Q*1.0000001
            while (Q*W/(hi-R)).sum()>0.5: hi=base+2*(hi-base)
            for _ in range(200):
                mid=(lo+hi)/2
                if (Q*W/(mid-R)).sum()>0.5: lo=mid
                else: hi=mid
                if hi-lo<4e-16*max(1,hi): break
            new[i]=(lo+hi)/2
        vals.append(new); G.append(full(k+1))
    return kap,vals,G,interp
for Q in [1.1,1.25,1.5,2,4,5,8]:
    out=[]
    for n,ng in ((16,30),(32,60)):
        kap,vals,G,_=solveR(Q,n,ng); out.append(vals[-1].max())
    print(Q,["%.10f"%x for x in out],flush=True)
