# Curated by Paata Ivanisvili
# Audit of N133 (constructor B): attack on Theorem LF1 where the spectrum adapts to H. For a hole set H (Cantor dust, periodic
# holes at one, two or three scales, geometric accumulation) frequencies (+-f) are added greedily so that V=log sup |p(y)| is
# maximal; then H is optimised for this spectrum. Printed: V/(n rho+1) and V/(n rho) after every phase.
import numpy as np, sys, time
from lf1_attack import basis, lp, climb
seed=int(sys.argv[1]); rho=float(sys.argv[2]); nmax=int(sys.argv[3]); rng=np.random.default_rng(seed); N=900; x=(np.arange(N)+0.5)/N*2-1; iy=N//2; t0=time.time(); m=int(round(rho*N))
def fit(H):
    H=H.copy(); H[iy]=True; idx=np.where(H)[0]; d=m-len(idx)
    if d<0:
        o=idx[np.argsort(-np.abs(idx-iy))][:-d]; H[o]=False
    elif d>0:
        c=np.where(~H)[0]; near=np.array([np.min(np.abs(idx-j)) for j in c]); H[c[np.argsort(near+1e-3*np.abs(c-iy))[:d]]]=True
    return H
def per(P,w,span=1.0): return (np.abs((x-x[iy]+P/2)%P-P/2)<=w/2)&(np.abs(x)<span)
Hs={'interval':fit(np.zeros(N,bool)),'per 0.2':fit(per(0.2,2*rho*0.1)),'per 0.08':fit(per(0.08,2*rho*0.04)),
    'two scales':fit(per(0.5,rho*0.5)|per(0.1,rho*0.05)),'three scales':fit(per(0.7,rho*0.25)|per(0.2,rho*0.07)|per(0.06,0.003))}
c=np.zeros(N,bool)
for a in np.ndindex(*(3,)*3): c[int(np.clip(iy+(a[0]-1)*0.35*N/2+(a[1]-1)*0.1*N/2+(a[2]-1)*0.03*N/2,0,N-1))]=True
Hs['cantor']=fit(c); g=np.zeros(N,bool); g[[int(np.clip(iy+s*2**k,0,N-1)) for k in range(9) for s in (1,-1)]]=True; Hs['geometric']=fit(g)
cand=[round(f,3) for f in np.concatenate([np.arange(0.1,3,0.1),np.arange(3,12,0.25),np.arange(12,50,0.5)])]
for name,H in Hs.items():
    sel=[0.0]; V=0
    while 2*(len(sel))+1<=nmax:
        best=(-1,None); C=[f for f in cand if f not in sel]; C=list(rng.choice(C,min(45,len(C)),replace=False))
        for f in C:
            B=basis('freq',sel+[f],x,rng); r=lp(B,iy,H)
            if r is not None and r[0]>best[0]: best=(r[0],f)
        if best[1] is None: break
        sel.append(best[1])
    B=basis('freq',sel,x,rng); n=B.shape[1]; V=np.log(lp(B,iy,H)[0]); v2,H2=climb(B,iy,H,25); V2=np.log(v2)
    print('%-13s n=%d n rho=%.2f greedy V=%.3f  after hole optimisation V=%.3f  V/(n rho+1)=%.3f V/(n rho)=%.3f freq=%s %.0fs'%(name,n,n*rho,V,V2,V2/(n*rho+1),V2/(n*rho),np.round(sorted(sel),2).tolist(),time.time()-t0),flush=True)
