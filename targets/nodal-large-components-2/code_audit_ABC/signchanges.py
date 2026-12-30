# Curated by Paata Ivanisvili
# Independent check of Part A: mean number L_n of sign changes of T(f_t), 0<=t<=pi, for small even n
import numpy as np, sys
from scipy.ndimage import label
from math import lgamma
rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 1)
n=int(sys.argv[1]); S=int(sys.argv[2])
Mth=max(40,14*n); Mph=2*Mth
th=(np.arange(Mth)+0.5)*np.pi/Mth; ph=np.arange(Mph)*2*np.pi/Mph
def basis(n):
    # orthonormal-in-law basis e_k(theta,phi), sum e_k^2=1, via the backward recursion in the order k
    B=[]
    ct=np.cos(th)/np.sin(th)
    R=np.zeros((n+2,Mth))
    # R_n = sqrt((2n)!)/(2^n n!) sin^n
    ln=0.5*lgamma(2*n+1)-n*np.log(2)-lgamma(n+1)
    R[n]=np.exp(ln+n*np.log(np.sin(th)))
    for k in range(n,0,-1):
        R[k-1]=(2*k*ct*R[k]-np.sqrt((n-k)*(n+k+1.0))*R[k+1])/np.sqrt((n+k)*(n-k+1.0))
    out=[np.outer(R[0],np.ones(Mph))]
    for k in range(1,n+1):
        out.append(np.sqrt(2)*np.outer(R[k],np.cos(k*ph))); out.append(np.sqrt(2)*np.outer(R[k],np.sin(k*ph)))
    return np.array(out)
B=basis(n)
assert abs((B**2).sum(0)-1).max()<1e-6
B=B.reshape(2*n+1,-1)
def ess(pos):
    # does the set contain a path from x to -x ? (periodic in phi, poles: rows 0 and Mth-1 are rings around the poles)
    ext=np.concatenate([pos,pos],axis=1)
    lab,m=label(ext)
    # union of labels under periodic shift
    par=np.arange(m+1)
    def find(a):
        while par[a]!=a:
            par[a]=par[par[a]]; a=par[a]
        return a
    a=lab[:,:Mph]; b=lab[:,Mph:]
    pairs=np.unique(np.stack([a[pos],b[pos]],1),axis=0)
    for x,y in pairs:
        x,y=find(x),find(y)
        if x!=y: par[x]=y
    root=np.array([find(i) for i in range(m+1)])
    L=root[a]
    anti=np.roll(L[::-1],Mph//2,axis=1)
    return bool(np.any((L==anti)&pos))
K=int(60*n)  # time steps
ts=np.linspace(0,np.pi,K+1)
tot=[];bad=0
for s in range(S):
    a=rng.standard_normal(2*n+1); b=rng.standard_normal(2*n+1)
    fa=a @ B; fb=b @ B
    T=[]
    for t in ts:
        f=(np.cos(t)*fa+np.sin(t)*fb).reshape(Mth,Mph)
        p=ess(f>0); q=ess(f<=0)
        if p==q: bad+=1; T.append(T[-1] if T else 0)
        else: T.append(1 if p else -1)
    T=np.array(T); T=T[T!=0]
    tot.append(np.sum(T[1:]!=T[:-1]))
tot=np.array(tot)
print(f"n={n} samples={S} grid={Mth}x{Mph} steps={K}: L_n = {tot.mean():.2f} +- {tot.std()/np.sqrt(S):.2f}; odd counts {np.mean(tot%2==1):.2f}; undecided steps {bad/(S*(K+1)):.4f}")
