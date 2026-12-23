# Curated by Paata Ivanisvili
# sanity checks of the inequalities in Theorem D, Prop F, Theorem E(3) on the circle and on [-1,1]
import numpy as np
rng=np.random.default_rng(7)
def seq(P,n,tau,mode):
    lw=np.zeros(len(P)); idx=[]; alive=np.ones(len(P),bool); lt=np.log(tau)
    for m in range(n):
        if m==0: j=int(rng.integers(len(P)))
        else:
            mx=lw[alive].max(); ok=np.where(alive&(lw>=mx+lt))[0]
            if mode=='leja': j=ok[np.argmax(lw[ok])]
            elif mode=='rand': j=int(rng.choice(ok))
            else:
                X=P[idx]; k=int(np.argmin([np.log(np.abs(X[i]-np.delete(X,i))).sum() for i in range(max(0,len(X)-40),len(X))])) if len(X)>1 else 0
                k=max(0,len(X)-40)+k; j=ok[np.argmin(abs(P[ok]-X[k]))]
        idx.append(int(j)); alive[j]=False
        with np.errstate(divide='ignore'): lw+=np.log(np.abs(P-P[j]))
    return P[idx]
G=6000
sets={'circle':(np.exp(2j*np.pi*(np.arange(G)+.5)/G),0.0,1.0,1.0,2.0),          # P, log c, A, b, diam
      'interval':(np.cos(np.pi*(np.arange(G)+.5)/G)+0j,np.log(.5),2.0,0.5,2.0)}
N=300
worst={}
for name,(P,lc,A,b,dia) in sets.items():
    for tau,mode in ((1.0,'leja'),(0.5,'rand'),(0.2,'pile'),(0.05,'pile')):
        X=seq(P,N,tau,mode); l0=np.log(1/tau)
        LG=np.log(np.abs(P[:,None]-X[None,:])+1e-300)           # log|z-x_j| on the grid
        M=np.zeros(N+1); w=np.zeros(len(P)); a=np.zeros(N+1); lam=np.zeros(N+1)
        D=np.abs(X[:,None]-X[None,:]); np.fill_diagonal(D,1); LD=np.log(D)
        sumA=0.0; mD=-9e9; mF=-9e9; mE=-9e9
        phi=np.angle(X); s=0.0
        for n in range(1,N+1):
            w+=LG[:,n-1]; M[n]=w.max()-n*lc
            s+=np.cos(phi[n-1])
            if n%10 and n>40: continue
            wd=LD[:n,:n].sum(1)                                   # log|w_n'(x_k)|
            lL=np.array([(w-LG[:,k]).max() for k in range(n)])-wd # log||L_{k,n}||
            a[n]=np.maximum(lL,0).mean()
            lam[n]=np.exp(np.logaddexp.reduce(np.array([(w-LG[:,k])-wd[k] for k in range(n)]),axis=0).max())
            bound=A+np.log(n)/b+lc+M[n]-(2/n)*M[1:n].sum()+2*(1-1/n)*l0
            mD=max(mD,a[n]-bound)
            mF=max(mF,M[n]-(np.log(1+lam[n])+np.log(dia)+A+np.log(n)/b))
            if name=='circle': mE=max(mE,abs(s)/2-2*M[n])
        print('%-8s tau=%.2f %-5s max(a_n-bound_D)=%.2f max(M_n-bound_F)=%.2f %s  a_N=%.2f M_N=%.2f logLam_N=%.2f'%(name,tau,mode,mD,mF,('max(E3)=%.2f'%mE if name=='circle' else ''),a[N],M[N],np.log(lam[N])),flush=True)
