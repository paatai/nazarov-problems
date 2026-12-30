# Curated by Paata Ivanisvili
# Own test of constructor_B8.md: the clean chain with fat targets. Discs are small compared with their distances, so harmonic measures
# are computed from linear systems with self-energies log 1/d_i (relative error O(1/A)). Tests: Lemmas 1, 3, 5, 6, 7, 13, 14, Prop. 8.
import numpy as np, sys
from math import log, log2, floor
rng=np.random.default_rng(0)
lg=lambda z: np.where(z==0,-np.inf,np.log(np.where(z==0,1,np.abs(z))))
def leja(K,N,tau,mode):
    i=rng.integers(len(K)); x=[K[i]]; V=lg(K-x[0]); M=[0.0,V.max()]; y=K[rng.integers(len(K))]
    for t in range(1,N+1):
        ok=np.where(V>=V.max()+np.log(tau)-1e-12)[0]; k=V.argmax() if mode=="max" else (rng.choice(ok) if mode=="rand" else ok[np.argmin(np.abs(K[ok]-y))])
        x.append(K[k]); V=V+lg(K-K[k]); M.append(V.max())
    return np.array(x),np.array(M[:N+1])
def solve(k,rhs):                                                # weights pi (columns) and c with sum pi=1: k pi - c = rhs
    n=len(k); A=np.ones((n+1,n+1)); A[:n,:n]=k; A[n,n]=0; s=np.linalg.solve(A,np.vstack([rhs,np.ones(rhs.shape[1])])); return s[:n],-s[n]
def clusters(d,E,b,A):                                           # maximal isolated subsets of E relative to X=x_b (single linkage)
    cl=[[e] for e in E]; best=[list(c) for c in cl]; iso=[]; 
    def test(c):
        r=[e for e in E if e not in set(c)]+[b]; dd=d[np.ix_(c,r)].min(); return (d[np.ix_(c,c)].max() if len(c)>1 else 0)<=dd/(20*A),dd
    act=[list(c) for c in cl]; cand=[list(c) for c in cl]
    while len(act)>1:
        D=np.array([[d[np.ix_(p,q)].min() if i!=j else np.inf for j,q in enumerate(act)] for i,p in enumerate(act)]) if len(act)<=60 else None
        if D is None: return cl
        i,j=np.unravel_index(D.argmin(),D.shape); new=act[i]+act[j]; act=[a for t,a in enumerate(act) if t not in(i,j)]+[new]; cand.append(new)
    cand=[c for c in cand if test(c)[0]]; cand.sort(key=len,reverse=True); out=[]; seen=set()
    for c in cand:
        if not (set(c)&seen): out.append(c); seen|=set(c)
    return out
def run(x,M_,ell,j,A=None,MM=None,clust=False):
    N=len(x)-1; d=np.abs(x[:,None]-x[None,:]); dd=d.copy(); np.fill_diagonal(dd,np.inf); dN=dd.min(); L=log(1/dN)+log(N)+10
    A=L**30 if A is None else A; MM=L**20 if MM is None else MM; eps=dN/(1000*A); a=log(A); kM=(MM-1)/(MM+1); Le=-log(eps); Lam=2*Le; kap=1+floor(log2(N))
    k0=-np.log(np.where(d==0,1,d)); ks=k0+Le*np.eye(N+1)
    # exact chain of B7: Q, Gam, Hmax
    PI=np.zeros((N+1,N+1)); c=np.zeros(N+1); lam=np.zeros(N+1)
    for s in range(N): S=np.arange(s+1,N+1); p_,c_=solve(ks[np.ix_(S,S)],ks[S,s][:,None]); PI[s,S]=p_[:,0]; c[s]=c_[0]; lam[s]=Le+c[s]-p_[:,0] @ k0[S,s]
    pe=np.zeros(N+1); pe[j]=1
    for r in range(j,N): pe=pe+pe[r]*PI[r]
    R_=np.arange(j,N); Q=(pe[R_]*lam[R_]).sum(); Gam=((N-R_)*pe[R_]*c[R_]).sum(); D=np.full((N+1,N+1),-np.inf)
    for l in range(N): D[l,l+1:N+1]=M_[l+1:N+1]-M_[l]+np.append([0.0],np.cumsum(k0[l,l+1:N]))
    Dm=D[np.isfinite(D)].max(); H=ell+max(0,Dm+Le)
    # clean chain
    T=np.zeros((N+1,N+1)); lgD=np.zeros((N+1,N+1)); Rb=np.array([dd[b,b+1:].min() for b in range(N)]+[np.inf])
    for b in range(N):
        E=list(range(b+1,N+1)); C=clusters(d,E,b,A) if clust else [[e] for e in E]; Y=[max(cc) for cc in C]
        di=np.array([d[np.ix_(cc,[e for e in E if e not in set(cc)]+[b])].min()/A for cc in C]); k=k0[np.ix_(Y,Y)]+np.diag(-np.log(di)); w,_=solve(k,k0[Y,b][:,None]); T[b,Y]=w[:,0]; lgD[b,Y]=np.log(d[b,Y])-np.log(di)
    assert T.min()>-1e-9; P=T*kM; p=np.zeros(N+1); p[j]=1
    for r in range(j,N): p=p+p[r]*P[r]
    V=p[j:N].sum(); Cost=sum(p[b]*(P[b,:N]*lgD[b,:N]).sum() for b in range(j,N))
    r={}; r['s3']=(ell+1)*V+Cost+(1-kM)*V*(max(lgD[:,:N].max(),0)+max(Dm,0))-D[j,N]; r['cost/(aV)']=Cost/(a*V); r['13']=max((P[b,b+1:N]*np.log(d[b,b+1:N]/Rb[b])).sum() for b in range(N-1))/a
    blk=np.array([floor(log2(N-s)) for s in range(N)]+[-1]); Exc=set(s for s in range(j+1,N) if d[s,j]<Rb[s]/10); r1=r5=r6=0; EJ=0; tot=0
    for kk in range(kap):
        S=np.arange(max(0,N-2**kk+1),N+1)
        if j>=S[0]: continue
        T_=np.arange(j+1,S[0]); 
        if len(T_)==0: continue
        ke=k0[np.ix_(S,S)]+np.eye(len(S))*(-log(2*eps)); w,cc=solve(ke,k0[S,j][:,None]); psi=k0[j,:]+cc[0]-w[:,0] @ k0[S,:]
        r5=max(r5,(4*p[T_]/psi[T_]).max())
        for k1 in range(kk,kap):
            t=[s for s in T_ if blk[s]<=k1]; 
            if t: r1=max(r1,psi[t].sum()/(H+(1+ell)*Q+2.0**(k1-kk+1)*Gam))
        good=[s for s in T_ if blk[s]==kk and s not in Exc and psi[s]>=N**-3.0]; tot+=psi[good].sum() if good else 0
        for m in set(floor(-log2(psi[s])) for s in good):
            G=[s for s in good if floor(-log2(psi[s]))==m]; q=np.zeros(N+1); q[j]=1; th=0
            for b in range(j,N):
                if b in G: th+=q[b]; continue
                q=q+q[b]*P[b]
            if th<=0: continue
            r6=max(r6,p[G].sum()/(2*(th*psi[G].sum())**.5)); EJ+=th
    a1=log(2+L+H+Q+Gam); r.update({'1':r1,'5':r5,'6':r6,'EJ/(kap a1)':EJ/(kap*a1),'8':V/(3*L+2*(max(EJ,1e-9)*(kap*H+(1+ell)*Q+2*Gam))**.5),'V':V,'V7':pe[j:N].sum(),'maxD':Dm,'ratio':(max(Dm,0)+Le)/(L*kap),'L':L}); return r
