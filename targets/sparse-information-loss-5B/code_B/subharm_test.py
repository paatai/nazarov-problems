# Curated by Paata Ivanisvili
# Numerical test (not a proof): is |grad P|^q subharmonic in R^{n+1}_+, P(x,t)=int (m t^2+sum_k|x-y_k|^2)^{-(mn-1)/2} dnu^m, for discrete nu >= 0?
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def test(n,m,q,trials=60,npt=150):
    b=m*n-1; worst=1e9; arg=None; N=n+1; I=np.eye(N)
    for _ in range(trials):
        k=rng.integers(2,4)
        pts=rng.normal(size=(k,n))*rng.choice([0.1,1,3],size=(k,1)); mass=np.exp(rng.normal(size=k)*1.5)
        idx=np.array(list(itertools.product(range(k),repeat=m)))
        Y=pts[idx]; W=np.prod(mass[idx],axis=1)      # (K,m,n),(K)
        t=np.abs(rng.normal(size=npt))*rng.choice([0.01,0.3,1],size=npt)+1e-3; x=rng.normal(size=(npt,n))*rng.choice([0.3,1,3],size=(npt,1))
        D=x[:,None,None,:]-Y[None]                  # (pt,K,m,n)
        s=D.sum(2); R2=m*t[:,None]**2+(D**2).sum((2,3))
        L=np.concatenate([np.broadcast_to((m*t)[:,None,None],s.shape[:2]+(1,)),s],axis=2) # (pt,K,N)
        a=-b/2
        f1=a*R2**(a-1)*W; f2=a*(a-1)*R2**(a-2)*W; f3=a*(a-1)*(a-2)*R2**(a-3)*W
        g=2*np.einsum('pk,pki->pi',f1,L)
        H=4*np.einsum('pk,pki,pkj->pij',f2,L,L)+2*m*f1.sum(1)[:,None,None]*I
        # gradient of trace of Hessian: d_i sum_j (4 f2 L_j^2 + 2m f1)= sum_j 8 f3 L_i L_j^2 + 8 m f2 L_i (from L_j^2) + 4 m N f2 L_i
        LL=(L**2).sum(2)
        lapg=8*np.einsum('pk,pki,pk->pi',f3,L,LL)+(8*m+4*m*N)*np.einsum('pk,pki->pi',f2,L)
        G2=(g**2).sum(1); Hg=np.einsum('pij,pj->pi',H,g); HH=(H**2).sum((1,2))
        val=(HH+(g*lapg).sum(1)+(q-2)*(Hg**2).sum(1)/G2)/HH
        j=np.nanargmin(val)
        if val[j]<worst: worst=val[j]; arg=(pts.tolist(),mass.tolist(),t[j],x[j].tolist())
    return worst,arg
for n,m in [(2,1),(3,1),(1,2),(1,3),(2,2)]:
    q=(n-1)/(m*n)
    for qq in [q,0.5*(q+1/m),1/m]:
        w,arg=test(n,m,qq); print(n,m,round(qq,4),'min',round(float(w),4),flush=True)
        if m>1 and w<-1e-6: print('   at',arg,flush=True)
