# Curated by Paata Ivanisvili
# A_n = log||w_n||_K - min_k log|w_n'(x_k)| for n up to 2000 (max over checkpoints)
import numpy as np, time
def cantor(level):
    P=np.array([0.0])
    for _ in range(level): P=np.concatenate([P/3,P/3+2/3])
    return np.unique(np.round(P,13)).astype(complex)
G=2**14
sets={'circle':np.exp(2j*np.pi*np.arange(G)/G),'interval':np.cos(np.pi*np.arange(G+1)/G)+0j,'cantor1D':cantor(14)}
def run(P,n,tau,mode,chk):
    lw=np.zeros(len(P)); idx=[]; alive=np.ones(len(P),bool); out={}
    for m in range(n):
        if m==0: j=0
        else:
            mx=lw[alive].max(); ok=np.where(alive&(lw>=mx+np.log(tau)))[0]
            if mode=='leja': j=ok[np.argmax(lw[ok])]
            else:
                X=P[idx]; D=abs(X[-60:,None]-X[None,:]); D[D==0]=1; ld=np.log(D).sum(1); k=len(idx)-60+int(np.argmin(ld)) if len(idx)>=60 else int(np.argmin(ld))
                j=ok[np.argmin(abs(P[ok]-X[k]))]
        idx.append(j); alive[j]=False
        with np.errstate(divide='ignore'): lw+=np.log(abs(P-P[j]))
        if m+1 in chk:
            X=P[idx]; ld=np.empty(m+1)
            for a in range(0,m+1,256):
                D=abs(X[a:a+256,None]-X[None,:]); D[D==0]=1; ld[a:a+256]=np.log(D).sum(1)
            out[m+1]=lw[alive].max()-ld.min()
    return out
chk={60,125,250,500,1000,2000}
for name,P in sets.items():
    for tau,mode in ((1.0,'leja'),(0.3,'pile')):
        t=time.time(); o=run(P,2000,tau,mode,chk)
        print(name,mode,tau,' '.join('n=%d:%.2f'%(k,v) for k,v in sorted(o.items())),'%.0fs'%(time.time()-t),flush=True)
