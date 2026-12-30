# Curated by Paata Ivanisvili
# Small numerical tests of statements 1 and of Lemma B (dense part), a=1/5, b=1/4 (theta=log5/log4 irrational, s=0.9307) and a=0.1, b=0.12 (s=0.628) and a=0.2, b=0.07 (s=0.691).
import numpy as np, itertools
rng=np.random.default_rng(1)
def sums(r,m):
    # all values (1-r)(1+sum_{i=1}^m d_i r^i), d_i in {-1,0,1}, with t=number of non-zero digits
    v=np.array([1.]); t=np.array([0])
    for i in range(1,m+1):
        v=np.concatenate([v-r**i,v,v+r**i]); t=np.concatenate([t+1,t,t+1])
    return (1-r)*v,t
def testB(a,b,ms,rho=.5,lam=1.,nz=4000):
    th=np.log(1/a)/np.log(1/b); s=np.log(2)*(1/np.log(1/a)+1/np.log(1/b)); print("a=%.3f b=%.3f theta=%.4f s=%.4f"%(a,b,th,s))
    wm,wp=(1-2*a)/2,2/(1-2*b); zs=np.exp(rng.uniform(np.log(wm),np.log(wp),nz)); U4,_=sums(a,3); V4,_=sums(b,3); zs=np.concatenate([zs,(U4[:,None]/V4[None,:]).ravel()]); zs=zs[(zs>=wm)&(zs<=wp)]
    for m in ms:
        mm=int(np.ceil(m*th)); U,tU=sums(a,m); V,tV=sums(b,mm); o=np.argsort(V); V=V[o]; tV=tV[o]; r=(2+lam)*a**m+a**m/1.+zs.max()*b**mm; best_d=0; best_s=0; best_all=0
        cum=np.zeros((mm+1,len(V)+1)); 
        for k in range(mm+1): cum[k,1:]=np.cumsum(tV==k)
        for z in zs[rng.permutation(len(zs))[:1500]]:
            lo=np.searchsorted(V,(U-r)/z,'left'); hi=np.searchsorted(V,(U+r)/z,'right'); act=hi>lo
            if not act.any(): continue
            cnt=cum[:,hi[act]]-cum[:,lo[act]]; T=tU[act][None,:]+np.arange(mm+1)[:,None]; w=cnt*2.**(-T); d=w[T>=rho*(m+mm)].sum(); sp=w[T<rho*(m+mm)].sum()
            best_d=max(best_d,d); best_s=max(best_s,sp); best_all=max(best_all,d+sp)
        print("  m=%d m'=%d: max over z of dense part %.3f, sparse part %.3f, total %.3f"%(m,mm,best_d,best_s,best_all))
def testLemma1(a,b,n,lam,trials=300):
    th=np.log(1/a)/np.log(1/b); k=int(np.ceil(n*th)); W=np.array(list(itertools.product([0,1],repeat=n))) @ (a**np.arange(n))*(1-a); Wb=np.sort(np.array(list(itertools.product([0,1],repeat=k))) @ (b**np.arange(k))*(1-b)*lam)
    M=[]
    for _ in range(trials):
        p=(1-a)*(rng.integers(0,2,60)*a**np.arange(60)).sum()+lam*(1-b)*(rng.integers(0,2,60)*b**np.arange(60)).sum()
        # pi(Q)=[w+w', w+w'+a^n+lam b^k] hull; distance to p <= a^n
        lo=np.searchsorted(Wb,p-a**n-(a**n+lam*b**k)-W,'left'); hi=np.searchsorted(Wb,p+a**n-W,'right'); M.append((hi-lo).sum())
    return np.mean(M),np.max(M)
testB(.2,.25,range(2,10)); testB(.1,.12,range(2,10)); testB(.2,.07,range(2,10))
for lam in (1.,np.sqrt(2),.8/.75):
    print("M_n(p), a=.2,b=.25, lambda=%.4f:"%lam," ".join("n=%d mean %.2f max %d;"%((n,)+testLemma1(.2,.25,n,lam)) for n in (4,6,8,10,12)))
