# Curated by Paata Ivanisvili
# Random search against (A3)(b) of audit_hostile_A.md: dyadic model on [0,1), pairs of cascades, 1/2-sparse family, eps = 0.3.  Evidence only.
# Output of the run of 21 December 2026 (nine minutes): largest norm^2/M_sep  1.956 (L = 6), 1.867 (L = 8), 1.114 (L = 10, few steps).
import numpy as np
rng=np.random.default_rng(7)
def lev(m,L):
    o=[None]*(L+1); o[L]=m
    for k in range(L-1,-1,-1): o[k]=o[k+1].reshape(-1,2).mean(1)
    return o
def build(p,L,t):   # cascade from splitting ratios p (list per level)
    m=np.array([t])
    for k in range(L): m=np.stack([2*m*p[k],2*m*(1-p[k])],1).ravel()
    return m
def sparse(L):
    S=[]; st=[(0,0)]
    while st:
        k,j=st.pop(); S.append((k,j)); 
        if k+2<=L:
            ch=np.arange(4*j,4*j+4); st+=[(k+2,int(c)) for c in ch[rng.permutation(4)[:2]]]
        # half of the area: 1/2-sparse
    return S
def norm2(m,w,S,L):
    N=2**L; M=np.zeros((N,N)); a=np.sqrt(m/N); b=np.sqrt(w/N)
    for k,j in S:
        W=2**(L-k); I=slice(j*W,(j+1)*W); M[I,I]+=2.0**k*np.outer(b[I],a[I])
    return np.linalg.norm(M,2)**2
eps=.3
def Msep(m,w,L):
    A,B=lev(m,L),lev(w,L); r=0; r2=0
    for k in range(L+1):
        ok=(A[k]>1e-300)&(B[k]>1e-300); a,b=A[k][ok],B[k][ok]
        if len(a):
            r=max(r,(a*b*(1+abs(np.log(a))+abs(np.log(b)))**(1+eps)).max()); r2=max(r2,(a*b*(1+abs(np.log(a)))**(1+eps)*(1+abs(np.log(b)))**(1+eps)).max())
    return r,r2
for L in (6,8,10):
    best=0; best2=0
    for rs in range(4):
        S=sparse(L); mode=rs%4
        c=[.5,.1,.02,.3][mode]
        p=[np.clip(rng.beta(c,c,2**k),1e-9,1-1e-9) for k in range(L)]; q=[np.clip(1-x+0*x,1e-9,1-1e-9) for x in p]
        tm,tw=1.0,1.0
        def val(p,q,tm,tw):
            m,w=build(p,L,tm),build(q,L,tw); r,r2=Msep(m,w,L); v=norm2(m,w,S,L); return v/r, v/r2
        v,v2=val(p,q,tm,tw); it={6:1500,8:500,10:60}[L]
        for i in range(it):
            p2=[x.copy() for x in p]; q2=[x.copy() for x in q]; k=rng.integers(0,L); J=rng.integers(0,2**k,size=max(1,int(rng.choice([1,2,2**k//4+1]))))
            f=lambda x: 1/(1+(1/x-1)*np.exp(rng.normal(size=x.shape)*rng.choice([.2,1,3])))
            if rng.random()<.6: p2[k][J]=np.clip(f(p2[k][J]),1e-9,1-1e-9)
            if rng.random()<.6: q2[k][J]=np.clip(f(q2[k][J]),1e-9,1-1e-9)
            tm2,tw2=tm*np.exp(rng.normal()*.3),tw*np.exp(rng.normal()*.3)
            u,u2=val(p2,q2,tm2,tw2)
            if u>v: p,q,tm,tw,v=p2,q2,tm2,tw2,u
        best=max(best,v)
    print('L=%d: largest norm^2(sparse form)/M_sep found (separated condition, one log, eps=.3): %.3f'%(L,best),flush=True)
