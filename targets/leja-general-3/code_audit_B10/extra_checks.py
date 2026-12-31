# Curated by Paata Ivanisvili
# (A) (1.6) with kappa_- > 0;  (B) Lemma 3(a): lower bound of V outside the discs D_l(1) of unvisited tips, for all visited sets on the periodic comb, as a function of a.
import numpy as np
exec(open('kernels.py').read().split('S=[0.3')[0].replace('print("Lambda','pass;("Lambda')); S=[2.0,5.0,20.0]; P={s:pis(s) for s in S}; rng=np.random.default_rng(3); worst=0
def periodize(k,n,c2): L=(len(k)-1)//n*n; a=k[:L]; full=np.zeros(n); idx=np.arange(1,L); np.add.at(full,idx%n,a[1:]); np.add.at(full,(-idx)%n,a[1:]); full[0]+=a[0]; return full+2*c2/(L*n)
for n in [3,7,20]:
    for _ in range(4):
        m=rng.integers(1,n+1); sig=np.zeros(n,bool); sig[rng.permutation(n)[:m]]=True; om=np.exp(2j*np.pi*np.arange(n)/n); D=np.abs(om[:,None]-om[None,:])+np.eye(n); Vl=np.log(D[:,sig]).sum(1)-np.log(n)*sig
        for s in S: k=periodize(P[s],n,s/(2*np.pi**2)); C=np.array([[k[(l-j)%n] for l in range(n)] for j in range(n)]); lhs=np.log(np.abs(np.exp(s/n)*om[:,None]-om[None,sig])).sum(1); worst=max(worst,np.abs(C @ Vl+np.log1p(-np.exp(-s))*C @ sig+m/n*s-lhs).max())
print("(1.6) with kappa_-=|sigma|/n: largest error %.1e"%worst)
for a in [1,2,4,8]:
    out=[]
    for n in [4,7,10]:
        om=np.exp(2j*np.pi*np.arange(n)/n); lg=lambda z: np.log(np.abs(z[:,None]-om[None,:])+1e-300); xs=np.concatenate([np.linspace(-3*a-5,-1.2,14),np.linspace(-1.1,1.1,23),np.linspace(1.2,12,9)]); ys=np.linspace(0,2*np.pi*n,16*n,endpoint=False); Zz=(xs[:,None]+1j*ys[None,:]).ravel(); dist=np.array([np.abs(Zz-2j*np.pi*l) for l in range(n)]+[np.abs(Zz-2j*np.pi*n)]); dist[0]=np.minimum(dist[0],dist[n]); dist=dist[:n]
        G=lg(np.exp(Zz/n)); q1=np.log(np.abs(np.exp(Zz)-1)+1e-300); KZ=np.concatenate([np.exp(-a/n)*np.exp(2j*np.pi*np.arange(8*n)/(8*n)),om]); GK=lg(KZ); mn=9
        for mask in range(1,2**(n-1)):
            E=np.array([mask>>i&1 for i in range(n)],bool); V=GK[:,E].sum(1).max()-G[:,E].sum(1)+q1; ok=(dist[~E]>=1).all(0)&(dist.min(0)>1e-9); mn=min(mn,V[ok].min())
        out.append("n=%d: %.3f"%(n,mn))
    print("a=%d: min V outside the discs of unvisited tips, over all visited sets: "%a+"  ".join(out),flush=True)
