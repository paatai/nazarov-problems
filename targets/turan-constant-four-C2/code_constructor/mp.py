# Curated by Paata Ivanisvili
# macroscopic sign property for random clustered lists: Re[E_k(x+i eta) - E_k(x*+i eta)] > 0 if x*<t_k<x and < 0 if x*<x<t_k ; E_k = -d/dt_k log q
import numpy as np
from flint import acb_mat, acb, arb, ctx
from multiprocessing import Pool
I_=acb(0,1)
def evc(cl,idx,z,der=0):
    X=z-acb(.5); ex=[(I_*arb(f)*X).exp() for f,k in cl]; out=[]
    for (i,a) in idx:
        f=arb(cl[i][0]); v=X**a
        out.append(v*ex[i] if der==0 else ((acb(a)*X**(a-1) if a>0 else acb(0))+I_*f*v)*ex[i])
    return out
def job(a):
    seed,s,mode=a; ctx.prec=3500; rng=np.random.default_rng(seed); n=int(rng.integers(20,31)); m=n-1; S=s*m
    if mode=='clusters':
        r=int(rng.integers(2,6)); w=rng.dirichlet(np.ones(r)*rng.choice([.7,3.]))*(n-r); f=np.floor(w).astype(int); o=np.argsort(-(w-f)); f[o[:n-r-f.sum()]]+=1; k=f+1; p=np.sort(rng.random(r)); p=(p-p[0])/(p[-1]-p[0]); cl=[(float(round((q-.5)*S*64)/64),int(c)) for q,c in zip(p,k)]
    else:
        k=int(rng.choice([1,2,3])); N=n//k; n=N*k; m=n-1; S=s*m; cl=[(float(round(((j)/(N-1)-.5)*S*4096)/4096),k) for j in range(N)]
    idx=[(i,a) for i,(q,c) in enumerate(cl) for a in range(c)]
    # zeros t: clusters or spread
    t=rng.random(m) if rng.random()<.5 else np.clip(rng.choice(rng.random(int(rng.integers(1,4))),m)+.06*(rng.random(m)-.5),0,1)
    t=np.sort(t); 
    if np.diff(t).min()<1e-6: return None
    A=acb_mat([evc(cl,idx,acb(float(x))) for x in t]+[evc(cl,idx,acb(.5,3.))]) # normalisation row: arbitrary functional
    rhs=[[acb(0)] for _ in range(m)]+[[acb(1)]]
    try: C=A.solve(acb_mat(rhs))
    except ZeroDivisionError: return None
    c=[C[j,0] for j in range(n)]; eta=.07; xs=np.linspace(-.0,1.,11); Z=[acb(float(x),eta) for x in xs]; ks=rng.choice(m,min(m,6),replace=False)
    qd=[sum((u*v for u,v in zip(evc(cl,idx,acb(float(t[j])),1),c)),acb(0)) for j in ks]
    R=acb_mat(n,len(ks))
    B=acb_mat([[(-qd[l] if i==ks[l] else acb(0)) for l in range(len(ks))] for i in range(n)]); X=A.solve(B)
    bad=0;tot=0;worst=0;inf=None
    ez=[evc(cl,idx,z) for z in Z]; q=[sum((u*v for u,v in zip(e,c)),acb(0)) for e in ez]
    for l,j in enumerate(ks):
        W=[(sum((e[i]*X[i,l] for i in range(n)),acb(0))/qq).real for e,qq in zip(ez,q)]
        if max(float(w.rad()) for w in W)>1e-9: return ('prec',)
        E=[-float(w.mid()) for w in W]
        for i0 in range(len(xs)):
            for i1 in range(i0+1,len(xs)):
                if min(abs(xs[i0]-t[j]),abs(xs[i1]-t[j]))<.15: continue
                if xs[i0]<t[j]<xs[i1]: v=E[i1]-E[i0]
                elif t[j]>xs[i1]: v=-(E[i1]-E[i0])
                else: continue
                tot+=1
                if v<-1e-9: bad+=1
                if v<worst: worst=v; inf=(n,[(round(f/m,2),k) for f,k in cl][:7],np.round(t[[0,m//3,2*m//3,-1]],2).tolist(),round(float(t[j]),2),round(float(xs[i0]),1),round(float(xs[i1]),1))
    return bad,tot,worst,inf
if __name__=="__main__":
    for mode in ('clusters','progr'):
        for s in (1.,2.,3.,4.,5.,6.):
            with Pool(8) as P: R=[r for r in P.map(job,[(1000*int(s)+i,s,mode) for i in range(160)],chunksize=4) if r]
            np_=sum(len(r)==1 for r in R); R=[r for r in R if len(r)>1]; w=min(R,key=lambda r:r[2]); print('precision failures',np_,end=' '); print("%s s=%.0f: lists %d, violations %d of %d (lists with violation %d), worst %.3f"%(mode,s,len(R),sum(r[0] for r in R),sum(r[1] for r in R),sum(r[0]>0 for r in R),w[2]),w[3],flush=True)
