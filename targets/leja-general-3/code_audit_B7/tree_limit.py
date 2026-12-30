# Curated by Paata Ivanisvili
# Is the factor L_N needed?  Limit delta -> 0 of hierarchical sets: log 1/|x-y| / log(1/delta) -> depth of the common ancestor (weighted tree).
# Exact greedy sequence (tau irrelevant in the limit; generic edge lengths, no ties). D_T = max_{l<t} [M_t - M_l + sum_{l<i<t} k(l,i)] in units log(1/delta).
# If D_T > 0 for one finite tree, then D >= c L_N for N fixed, delta -> 0.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1])); best=-1e9; cnt=0
def tree(nmax,depth,branch):
    paths=[()]; h=[()]
    for d in range(depth):
        new=[]; hh=[]
        for p,q in zip(paths,h):
            if d>0 and rng.random()<.25: new.append(p+(0,)); hh.append(q+(0.0,)); continue       # unary, zero length
            for b in range(1+rng.integers(1,branch+1)): new.append(p+(b,)); hh.append(q)
        # edge length below each vertex of this level
        ln={}; hh=[ (tuple(np.append(np.array(q[:d]),ln.setdefault(p[:-1],rng.exponential()))) if len(q)==d else q) for p,q in zip(new,hh)]
        paths,h=new,hh
        if len(paths)>nmax: idx=np.sort(rng.choice(len(paths),nmax,replace=False)); paths=[paths[i] for i in idx]; h=[h[i] for i in idx]
    return paths,h
def kernel(paths,h):
    P=np.array(paths); n,dp=P.shape; H=np.array(h); eq=np.ones((n,n),bool); k=np.zeros((n,n))
    for d in range(dp-1):
        eq=eq&(P[:,None,d]==P[None,:,d]); k+=np.where(eq,H[:,d+1][:,None],0)
    return k
for trial in range(int(sys.argv[2])):
    paths,h=tree(int(sys.argv[3]),int(rng.integers(2,6)),int(rng.integers(1,6))); 
    if len(paths)<6: continue
    k=kernel(paths,h); n=len(k); U=np.zeros(n); vis=np.zeros(n,bool); order=[]; M=[0.0]; N=int(n*.9)
    z=int(rng.integers(n))
    for t in range(N):
        if t>0: z=int(np.argmin(np.where(vis,np.inf,U)))
        order.append(z); vis[z]=True; U=U+k[z]; M.append(-np.min(np.where(vis,np.inf,U)))
    o=np.array(order); kk=k[np.ix_(o,o)]; np.fill_diagonal(kk,0); M=np.array(M); cs=np.cumsum(kk,axis=1); mx=kk.max(); D=-9
    for l in range(N-1):
        t=np.arange(l+1,N); D=max(D,(M[t]-M[l]+np.where(t-1>l,cs[l,t-1]-cs[l,l],0)).max())
    cnt+=1; best=max(best,D/mx)
print("trees",cnt,"largest D_T/max k = %.3e"%best)
