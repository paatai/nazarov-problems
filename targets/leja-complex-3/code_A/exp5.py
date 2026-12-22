# Curated by Paata Ivanisvili
# adversary maximizing the next excess: among near-max candidates choose x maximizing max_z [lw(z)+log|z-x|]
# report M_n = log||w_n|| - n log c  (c estimated from the final Fekete-type energy) and A_n = log||w_n|| - min_k log|w_n'(x_k)|
import numpy as np, time, sys
rng=np.random.default_rng(1)
def ifs(maps,level):
    P=np.array([0j])
    for _ in range(level): P=np.concatenate([f(P) for f in maps])
    return np.unique(np.round(P,12))
sets={'circle':np.exp(2j*np.pi*np.arange(4096)/4096),
      'interval':(np.cos(np.pi*np.arange(4097)/4096)+0j),
      'dust':ifs([lambda z,c=c: z/3+c for c in (0,2/3,2j/3,2/3+2j/3)],6),
      'dust5':ifs([lambda z,c=c: z/5+c for c in (0,4/5,4j/5,4/5+4j/5)],6)}
caps={'circle':1.0,'interval':0.5}
def run(P,n,tau,mode,chk):
    lw=np.zeros(len(P)); idx=[]; alive=np.ones(len(P),bool); lt=np.log(tau); out={}
    for m in range(n):
        if m==0: j=0
        else:
            mx=lw[alive].max(); ok=np.where(alive&(lw>=mx+lt))[0]
            if mode=='leja' or len(ok)==1: j=ok[np.argmax(lw[ok])]
            elif mode=='maxM':
                cand=ok if len(ok)<=60 else rng.choice(ok,60,replace=False)
                hi=np.where(alive)[0]; hi=hi[np.argsort(lw[hi])[-400:]]
                with np.errstate(divide='ignore'):
                    v=(lw[hi][None,:]+np.log(np.abs(P[cand][:,None]-P[hi][None,:]))).max(1)
                j=cand[np.argmax(v)]
            elif mode=='minD':
                X=P[idx]; cand=ok if len(ok)<=60 else rng.choice(ok,60,replace=False)
                with np.errstate(divide='ignore'): v=np.log(np.abs(P[cand][:,None]-X[None,:])).min(1)
                j=cand[np.argmin(v)]
        idx.append(j); alive[j]=False
        with np.errstate(divide='ignore'): lw+=np.log(abs(P-P[j]))
        if m+1 in chk:
            X=P[idx]; ld=np.empty(m+1)
            for a in range(0,m+1,512):
                D=abs(X[a:a+512,None]-X[None,:]); D[D==0]=1; ld[a:a+512]=np.log(D).sum(1)
            out[m+1]=(lw[alive].max(), lw[alive].max()-ld.min())
    return out
chk=[64,128,256,512,1024,1500]
for name,P in sets.items():
    # capacity: from Leja run, c ~ exp of slope of log||w_n||
    base=run(P,1024,1.0,'leja',[512,1024]); lc=caps.get(name) and np.log(caps[name]) or (base[1024][0]-base[512][0])/512
    for tau,mode in ((1.0,'leja'),(0.5,'maxM'),(0.2,'maxM'),(0.2,'minD')):
        t=time.time(); o=run(P,1500,tau,mode,chk)
        print('%-8s %-5s tau=%.1f '%(name,mode,tau)+' '.join('n=%d:M=%.1f,A=%.1f'%(k,v[0]-k*lc,v[1]) for k,v in o.items()),'%.0fs'%(time.time()-t),flush=True)
