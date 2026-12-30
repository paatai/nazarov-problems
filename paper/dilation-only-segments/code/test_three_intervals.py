# Curated by Paata Ivanisvili
# random test of inequality (2.5): lambda(J2) <= sqrt(lambda(J1)lambda(J3)) + d/delta'
import numpy as np
rng=np.random.default_rng(7); M=600; h=1.0/M; x=(np.arange(M)+.5)*h
worst=-9; used=0; mind=9
for trial in range(6000):
    dp=rng.uniform(.05,.9)
    # concave log density: min of affine functions, possibly truncated support
    k=rng.integers(1,5); sl=rng.normal(0,rng.choice([1,5,20]),k); ic=rng.normal(0,1,k)
    phi=np.exp(np.min(sl[:,None]*(x[None,:]-.5)+ic[:,None],axis=0)); phi/=phi.sum()
    Q=np.zeros(M,bool)
    for _ in range(rng.integers(1,4)):
        a=rng.uniform(0,1); Q|=(x>a)&(x<a+rng.uniform(0,.15))
    S=np.concatenate([[0],np.cumsum(Q)])           # cells
    e=np.arange(M+1)                                # end points y
    # core cells: conservative (t = cell end points both satisfy the condition for all y)
    ok=np.ones(M+1,bool)
    for t in range(M+1):
        ok[t]=np.all(np.abs(S-S[t])<=dp*np.abs(e-t)+1e-12)
    C=ok[:-1]&ok[1:]&~Q
    b=phi[C].sum()
    if not(1e-9<b<1-1e-9): continue
    d=1-b**dp-phi[Q].sum(); mind=min(mind,d)
    F=np.concatenate([[0],np.cumsum(phi)]); free=~(C|Q)
    idx=np.flatnonzero(np.diff(np.concatenate([[0],free.astype(int),[0]]))).reshape(-1,2)
    for (l,r) in idx:
        # J may extend outside I if it touches an end
        L=l-(200 if l==0 else 0); R=r+(200 if r==M else 0)
        for _ in range(12):
            if R-L<6: break
            w=rng.integers(1,max(2,(R-L)//3)); g=rng.integers(0,max(1,(R-L-w)//2)+1)
            c=rng.integers(L,R-w-2*g+1) if R-w-2*g>=L else None
            if c is None: continue
            m=lambda u:F[np.clip(u+w,0,M)]-F[np.clip(u,0,M)]
            v=m(c+g)-np.sqrt(m(c)*m(c+2*g))-d/dp
            worst=max(worst,v); used+=1
print("tests",used,"max of LHS-RHS",worst,"min d",mind)
