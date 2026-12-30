# Curated by Paata Ivanisvili
# w(t)=chi(Q(t)) on F_p^3 (or other homogeneous +-1 functions). Maximise the norm of (w^(a-b))_{A x B} over B_2-pairs (greedy growth from random starts).
import numpy as np, sys, time
p=int(sys.argv[1]); T=float(sys.argv[2]); kind=sys.argv[3]; D=int(sys.argv[4]) if len(sys.argv)>4 else 3; rng=np.random.default_rng(int(sys.argv[5]) if len(sys.argv)>5 else 0)
chi=np.array([0]+[1 if pow(x,(p-1)//2,p)==1 else -1 for x in range(1,p)])
G=np.stack(np.meshgrid(*[np.arange(p)]*D,indexing='ij'),-1)
if kind=='disc': w=chi[(G[...,0]*G[...,2]-G[...,1]**2)%p].astype(float)
elif kind=='rand': w=np.where(rng.random((p,)*D)<.5,1.,-1.)
elif kind=='hom':                       # random homogeneous degree 0
    w=np.zeros((p,)*D); seen=set()
    for t in np.ndindex(*(p,)*D):
        if any(t) and t not in seen:
            s=1. if rng.random()<.5 else -1.
            for m in range(1,p): u=tuple((m*x)%p for x in t); w[u]=s; seen.add(u)
elif kind=='xy': w=chi[(G[...,0]*G[...,1])%p].astype(float)
wh=np.fft.fftn(w)/p**D      # hat w (w real, even -> real)
wh[(0,)*D]=0
def sub(a,b): return tuple((x-y)%p for x,y in zip(a,b))
def ok(S,n):
    d=set(sub(x,y) for x in S for y in S if x!=y); new=set()
    for s in S:
        x=sub(n,s); y=sub(s,n)
        if x in d or x in new or y in new or x==y: return False
        new.add(x); new.add(y)
    return True
def norm(A,B):
    S=np.array([[wh[sub(a,b)] for b in B] for a in A]); u,s,v=np.linalg.svd(S); return s[0],u[:,0],v[0]
best=0;t0=time.time();runs=0
while time.time()-t0<T:
    A=[tuple(rng.integers(0,p,D))]; k=[tuple(x) for x in np.argwhere(abs(wh)>.5*abs(wh).max())]; B=[sub(A[0],k[int(rng.integers(len(k)))])]
    A=[tuple(map(int,A[0]))];B=[tuple(map(int,B[0]))]; val,u,v=norm(A,B); runs+=1
    while True:
        f=np.zeros((p,)*D,complex); 
        for b,c in zip(B,v): f[b]=np.conj(c)
        ga=abs(np.fft.fftn(np.fft.ifftn(f)*w))**2
        f=np.zeros((p,)*D,complex)
        for a,c in zip(A,u): f[a]=c
        gb=abs(np.fft.fftn(np.fft.ifftn(f)*w))**2
        o=np.argsort(-np.concatenate([ga.ravel()+1e-9*rng.random(p**D),gb.ravel()+1e-9*rng.random(p**D)]))[:400]; done=False
        for t in o:
            if rng.random()<.1: continue
            n=tuple(int(x) for x in np.unravel_index(t%p**D,(p,)*D))
            if n in A or n in B: continue
            if t<p**D:
                if ok(A,n): A.append(n);done=True;break
            elif ok(B,n): B.append(n);done=True;break
        if not done: break
        val,u,v=norm(A,B)
        if len(A)+len(B)>3*p**(D/2)+6: break
    if val>best: best=val; bst=(len(A),len(B))
print('p=%d D=%d %s: best norm %.4f sizes %s runs %d  #K(big)=%d'%(p,D,kind,best,bst,runs,(abs(wh)>.5/p**((D-1)/2)).sum()),flush=True)
