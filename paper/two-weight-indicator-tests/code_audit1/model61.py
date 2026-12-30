# Curated by Paata Ivanisvili
# Proposition 6.1 / Remark 6.2: hill climbing for sup ||V||^2 / max(K1,K2) on binary trees of depth m, D=1,2,
# with (fac=1) and without (fac=0) the factor 2^{d(eta,P)}; exact check of the example of Remark 6.2.
import numpy as np, sys, os
from multiprocessing import Pool
def tree(m):
    # nodes numbered 1..2^{m+1}-1 (heap); atoms = nodes of level m
    N=2**(m+1)-1; lev=np.array([int(np.log2(i)) for i in range(1,N+1)])
    anc=np.zeros((N,N),bool)  # anc[P,Q]: P contains Q
    for q in range(1,N+1):
        p=q
        while p>=1: anc[p-1,q-1]=True; p//=2
    return N,lev,anc
def ratio(par,m,D,fac,T):
    N,lev,anc=T; n0=2**m
    ls,lr,xi,mm,ze=par
    s=np.exp(ls); r=np.exp(lr)
    at=np.arange(n0-1,N)
    S=anc[:,at] @ s                       # sigma(P)
    F=anc[:,at]*s/S[:,None]             # averaging matrix
    X=np.einsum('pd,qd->qp',mm,xi)*(anc.T)*(lev[:,None]>lev[None,:])   # X[eta=q,P], P strictly contains q
    V=np.diag(ze) @ F+X @ F
    nrm=np.linalg.norm(np.sqrt(r)[:,None]*V/np.sqrt(s)[None,:],2)**2
    d=(lev[None,:]-lev[:,None])*anc     # d[P,eta]
    w=(2.0**(fac*d))*anc
    K1=max(((mm[:,i]**2)*(w @ (r*xi[:,i]**2))/S).max() for i in range(D))
    # z[S,eta]=ze+sum_{S>=P>eta}X
    z=np.zeros((N,N))
    for q in range(N):
        p=q; acc=ze[q]; z[q,q]=acc
        while p>0:
            p=(p+1)//2-1; acc=acc+X[q,p]; z[p,q]=acc
    K2=((z**2*anc) @ r/S).max()
    return nrm/max(K1,K2)
def climb(a):
    m,D,fac,seed,it=a
    rng=np.random.default_rng(seed); T=tree(m); N=T[0]
    par=[rng.normal(size=2**m)*.5,rng.normal(size=N)*.5,rng.normal(size=(N,D)),rng.normal(size=(N,D))*.5,rng.normal(size=N)*.3]
    best=ratio(par,m,D,fac,T); st=.3
    for k in range(it):
        q=[p.copy() for p in par]
        j=rng.integers(5)
        mask=rng.random(q[j].shape)<rng.choice([.03,.1,.5,1])
        q[j]=q[j]+st*mask*rng.normal(size=q[j].shape)
        v=ratio(q,m,D,fac,T)
        if v>best: best=v; par=q; st=min(st*1.3,1.5)
        else: st=max(st*.995,.01)
    return best
def remark(m):
    # example of Remark 6.2, binary tree, returns K1,K2 (without the factor) and the squared norm
    T=tree(m); N,lev,anc=T; n0=2**m; kap=np.zeros(N); kap[0]=1
    e=np.zeros(N)
    for p in range(1,n0):
        kap[2*p-1]=1.5*kap[p-1]; kap[2*p]=.5*kap[p-1]; e[2*p-1]=e[2*p]=np.sqrt(kap[p-1]/2)
    mm=np.zeros((N,1)); 
    for p in range(1,n0): mm[p-1,0]=e[2*p-1]-e[p-1]
    at=np.arange(n0-1,N); s=kap[at]*2.0**-m; r=np.full(N,1e-300); r[at]=2.0**-m
    par=[np.log(s),np.log(r),np.ones((N,1)),mm,-e]
    return ratio(par,m,1,0,T), ratio(par,m,1,1,T)
if __name__=='__main__':
    for m in range(2,9): print('Remark 6.2, depth',m,'||V||^2/max(K1,K2): without factor %.4f (>= m/6=%.4f), with factor %.4f'%(remark(m)[0],m/6,remark(m)[1]))
    it=int(sys.argv[1]) if len(sys.argv)>1 else 6000
    jobs=[(m,D,f,s,it) for m in (2,3,4,5) for D in (1,2) for f in (1,0) for s in range(6)]
    with Pool(8) as P: res=P.map(climb,jobs,chunksize=1)
    for m in (2,3,4,5):
        for D in (1,2):
            for f in (1,0):
                print('depth',m,'D',D,'factor' if f else 'no factor','best %.3f'%max(r for r,j in zip(res,jobs) if j[:3]==(m,D,f)))
