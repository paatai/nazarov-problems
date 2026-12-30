# Curated by Paata Ivanisvili
# Own test of Proposition 1, Lemma 4 and the explicit inequalities (3.2)-(3.8) of n162_B7_audit_version.md.
import numpy as np, sys
from math import log, log2, floor
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def leja(K,N,tau,mode,start=None):
    i=rng.integers(len(K)) if start is None else start; x=[K[i]]; lg=lambda z: np.where(z==0,-np.inf,np.log(np.where(z==0,1,np.abs(z)))); V=lg(K-x[0]); M=[0.0,V.max()]; y=K[rng.integers(len(K))]
    for t in range(1,N+1):
        ok=np.where(V>=V.max()+np.log(tau)-1e-12)[0]
        k=V.argmax() if mode=="max" else (rng.choice(ok) if mode=="rand" else ok[np.argmin(np.abs(K[ok]-y))])
        x.append(K[k]); V=V+lg(K-K[k]); M.append(V.max())
    return np.array(x),np.array(M[:N+1])
def analyse(x,M,ell,j,paths=400):
    N=len(x)-1; d=np.abs(x[:,None]-x[None,:]); np.fill_diagonal(d,np.inf); dl=d.min(); eps=dl/22; np.fill_diagonal(d,1); k=-np.log(d); np.fill_diagonal(k,-log(eps)); Le=-log(eps)
    PI=np.zeros((N+1,N+1)); c=np.zeros(N+1); lam=np.zeros(N+1); G=np.zeros((N+1,N+1))            # G[s,t]=G_s(t,s), t<s
    for s in range(N-1,-1,-1):
        S=np.arange(s+1,N+1); n=len(S); A=np.ones((n+1,n+1)); A[:n,:n]=k[np.ix_(S,S)]; A[n,n]=0
        sol=np.linalg.solve(A,np.append(k[s,S],1.0)); pi,c[s]=sol[:n],-sol[n]; PI[s,S]=pi; lam[s]=Le+c[s]-pi @ k[S,s]
        G[s,:s]=k[s,:s]+c[s]-pi @ k[np.ix_(S,np.arange(s))] if s>0 else G[s,:s]
    nu=np.zeros((N+1,N+1)); nu[j,j]=1; p=np.zeros(N+1); p[j]=1
    for t in range(j,N): nu[t+1]=nu[t]; nu[t+1,t]=0; nu[t+1]+=p[t]*PI[t]; p[t+1]=nu[t+1,t+1]
    # visiting probabilities by the chain itself
    P=np.zeros((N+1,N+1))
    for t in range(N): 
        q=np.zeros(N+1); q[t]=1
        for r in range(t,N): q=q+q[r]*PI[r]
        P[t]=q
    ea=max(abs(P[t,s]-G[s,t]/lam[s]) for t in range(j,N) for s in range(t+1,N))
    h=np.full((N+1,N+1),np.nan)                                                                     # h[t,i]=h_t(x_i), i>=t
    cs=np.cumsum(np.vstack([np.zeros(N+1),k*(1-np.eye(N+1))]),axis=0)
    for t in range(N+1): h[t,t:]=M[t]+cs[t,t:]
    D=np.full((N+1,N+1),-np.inf)
    for l in range(N): 
        a=np.cumsum(k[l,l+1:N]); D[l,l+1:N+1]=M[l+1:N+1]-M[l]+np.append([0.0],a)
    R=np.arange(j,N); b1=sum(p[t]*(lam[t]-(N-t)*c[t]-PI[t,t+1:] @ h[t,t+1:]) for t in R)+h[N,N]+sum(p[t]*h[t,t] for t in range(j+1,N)); eb=abs(D[j,N]+Le-b1)
    y=lambda t: nu[t,t:] @ h[t,t:]
    ec=0; X=lambda a,b: sum(p[s]*lam[s]*P[a:s,s].sum() for s in range(a+1,b))
    for _ in range(12):
        a,b=np.sort(rng.choice(np.arange(j,N+1),2,replace=False)); lhs=nu[b,b:] @ h[a,b:]; T=np.arange(a,b)
        rhs=y(a)-sum(p[t]*h[t,t] for t in T)+sum(p[t]*(PI[t,t+1:] @ h[a*0+t,t+1:]) for t in T)+X(a,b)-sum((s-a)*p[s]*c[s] for s in range(a,b)); ec=max(ec,abs(lhs-rhs))
    H=ell+max(0.0,(D[np.isfinite(D)]+Le).max()); hmax=np.nanmax(np.where(np.arange(N+1)[None,:]>np.arange(N+1)[:,None],h,np.nan)); hm=np.nanmin(h)
    kap=1+floor(log2(N)); Lam=2*Le; V=p[j:N].sum(); Gam=((N-R)*p[R]*c[R]).sum(); Q=(p[R]*lam[R]).sum(); blk=np.array([floor(log2(N-s)) for s in range(N)]+[-1]); r32=0; sX=0
    for k2 in range(kap):
        for k1 in range(k2,kap):
            idx=[s for s in R if k2<=blk[s]<=k1]
            if not idx: continue
            a,b=idx[0],idx[-1]+1; ex=X(a,b); r32=max(r32,ex/(H+ell*V+2.0**(k1-k2+1)*Gam)); sX+=ex*(k1==k2)
    # Monte Carlo for I = E sum I_k and the path inequality (3.4)
    Itot=0; bad=0; cum=np.cumsum(PI,axis=1)
    for _ in range(paths):
        s=j; rec=[]
        while s<N: rec.append(s); s=min(N,int(np.searchsorted(cum[s],rng.random()*cum[s,N])))
        rec=[s for s in rec if p[s]>=N**-2.0]; a=[log2(1/p[s]) for s in rec]; bl=[blk[s] for s in rec]; ub=sorted(set(bl),reverse=True); n=0; sw=0
        for i,B in enumerate(ub):
            n+=len({floor(a[q]+1e-12) for q in range(len(rec)) if bl[q]==B}); W=0
            for q in range(len(rec)):
                if bl[q]==B:
                    for r in range(q):
                        if bl[r]==B or (i>0 and bl[r]==ub[i-1]): W=max(W,a[r]-a[q])
            sw+=W
        Itot+=n; bad+=n>2*kap+2*log2(N)+3*sw+1e-9
    I=Itot/paths; L0=log2(1+H+ell*V+Gam); E1=Lam*I; b=1+ell
    r33=Q/(2*Lam*I+2*(2*Lam*I*(kap*H+ell*Q+2*Gam))**.5); r35=I/(6*kap*(6+log2(kap)+L0)); s38=(40*b*b*E1+6*b*(E1*kap*H)**.5-Gam/2)-(D[j,N]+Le); s37=((4+8*ell)*E1+4*(2*E1*kap*H)**.5+8*(E1*Gam)**.5)-Q
    s36=(b*Q-Gam)-(D[j,N]+Le); mD=D[np.isfinite(D)].max(); fin=(mD+Le)/(Lam*kap**2*log2(2+Lam*kap))
    return dict(N=N,LN=log(22/dl),ea=ea,eb=eb,ec=ec,pimin=min(PI[s,s+1:].min() for s in range(N)),cmin=c[:N].min(),lmin=lam[:N].min(),lmax_over=lam[:N].max()/Lam,hmin=hm,L4=hmax/H,r32=r32,r33=r33,r34bad=bad,r35=r35,s36=s36,s37=s37,s38=s38,maxD=mD,ratio=fin,steps=V)
