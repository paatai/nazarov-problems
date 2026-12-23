# Curated by Paata Ivanisvili
# Leja (tau=1) and adversarial tau-Leja on discretized fractal sets; A_n = log||w_n|| - min_k log|w_n'(x_k)|
import numpy as np, sys, time
def ifs(maps,level,z0=0j):
    P=np.array([z0])
    for _ in range(level): P=np.concatenate([f(P) for f in maps])
    return np.unique(np.round(P,12))
r3=1/3; th=np.pi*(3-5**.5)  # golden angle
sets={
 'dust':  ifs([lambda z,c=c: z*r3+c for c in (0,2/3,2j/3,2/3+2j/3)],7),
 'rot3':  ifs([lambda z,c=c: 0.4*np.exp(1j*th)*z+c for c in (0,1,0.5+0.8j)],9),
 'koch':  ifs([lambda z: z/3, lambda z: z/3*np.exp(1j*np.pi/3)+1/3, lambda z: z/3*np.exp(-1j*np.pi/3)+0.5+0.2887j, lambda z: z/3+2/3],7),
}
def run(P,n,tau,adv):
    lw=np.zeros(len(P)); idx=[]; alive=np.ones(len(P),bool)
    i0=0 if not adv else int(np.argmin(abs(P-P.mean())))
    out={}
    for m in range(n):
        if m==0: j=i0
        else:
            mx=lw[alive].max()
            if adv:
                ok=np.where(alive & (lw>=mx+np.log(tau)))[0]; j=ok[np.argmin(abs(P[ok]-P[idx[0]]))]
            else:
                cand=np.where(alive)[0]; j=cand[np.argmax(lw[cand])]
        idx.append(j); alive[j]=False
        with np.errstate(divide='ignore'): lw+=np.log(abs(P-P[j]))
        if m+1 in (50,100,200,400,800,1600):
            X=P[idx]; D=abs(X[:,None]-X[None,:]); np.fill_diagonal(D,1); ld=np.log(D).sum(1)
            out[m+1]=(lw[alive].max()-ld.min(), lw[alive].max()-ld[0])
    return out
for name,P in sets.items():
    for tau,adv in ((1.0,False),(0.5,True)):
        t=time.time(); o=run(P,1600,tau,adv)
        print(name,len(P),'tau',tau,'adv' if adv else 'leja',' '.join('n=%d:A=%.1f(A/logn=%.2f,x0:%.1f)'%(k,v[0],v[0]/np.log(k),v[1]) for k,v in o.items()),'%.0fs'%(time.time()-t),flush=True)
