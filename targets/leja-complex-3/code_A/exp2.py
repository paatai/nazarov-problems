# Curated by Paata Ivanisvili
# smarter adversary: among allowed points pick the one closest to the currently most crowded node
import numpy as np, time
def ifs(maps,level):
    P=np.array([0j])
    for _ in range(level): P=np.concatenate([f(P) for f in maps])
    return np.unique(np.round(P,12))
s=np.linspace(0,1,8001)
sets={'Lshape':np.unique(np.concatenate([s+0j,1j*s])),
      'cross': np.unique(np.concatenate([2*s-1+0j,1j*(2*s-1)])),
      'dust':  ifs([lambda z,c=c: z/3+c for c in (0,2/3,2j/3,2/3+2j/3)],7)}
def run(P,n,tau,mode):
    lw=np.zeros(len(P)); idx=[]; alive=np.ones(len(P),bool); out={}
    for m in range(n):
        if m==0: j=int(np.argmin(abs(P-P.mean())))
        else:
            mx=lw[alive].max(); ok=np.where(alive&(lw>=mx+np.log(tau)))[0]
            if mode=='leja': j=ok[np.argmax(lw[ok])]
            else:
                X=P[idx]; D=abs(X[:,None]-X[None,:]); np.fill_diagonal(D,1); k=int(np.argmin(np.log(D).sum(1)))
                j=ok[np.argmin(abs(P[ok]-X[k]))]
        idx.append(j); alive[j]=False
        with np.errstate(divide='ignore'): lw+=np.log(abs(P-P[j]))
        if m+1 in (100,200,400,800):
            X=P[idx]; D=abs(X[:,None]-X[None,:]); np.fill_diagonal(D,1); ld=np.log(D).sum(1)
            out[m+1]=lw[alive].max()-ld.min()
    return out
for name,P in sets.items():
    for tau,mode in ((1.0,'leja'),(0.5,'pile'),(0.1,'pile')):
        t=time.time(); o=run(P,800,tau,mode)
        print(name,mode,tau,' '.join('n=%d:A=%.2f'%(k,v) for k,v in o.items()),'%.0fs'%(time.time()-t),flush=True)
