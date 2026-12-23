# Curated by Paata Ivanisvili
# Sanity check (not used in the proofs) of two combinatorial identities in constructor_A.md:
# (A) Lemma 5: for x in X_xi, X = {Lam*l <= |x|_inf <= h/4}, the function prod u_i equals 1_Q + E with E = 0 off
#     {h/2 <= |y|_inf <= h + l/2}, and x lies in all the half-open cubes R_theta that occur in the expansion.
# (B) Lemma 1, Step 4: the signed sum of the 2^#W cubes R_theta equals sum_I (-1)^#I 1_{B_I}, and for generic h the
#     squared distances rho_I of the box centres (Z-coordinates 0) differ from rho_empty for I nonempty.
import numpy as np, itertools
rng=np.random.default_rng(0)
def ind(t,a,b): return ((t>a)&(t<=b)).astype(int)
def checkA(n,trials=200):
    l=1.0; h=64.0
    for _ in range(trials):
        x=rng.uniform(-h/4,h/4,size=n)
        while np.max(np.abs(x))<4*l: x=rng.uniform(-h/4,h/4,size=n)
        xi=np.where(x>l/2,1,np.where(x<=-l/2,-1,0))
        ivs=[]
        for i in range(n):
            if xi[i]==1: ivs.append([(1,-l/2,h-l/2),(-1,l/2,h+l/2)])
            elif xi[i]==-1: ivs.append([(1,l/2-h,l/2),(-1,-h-l/2,-l/2)])
            else: ivs.append([(1,-l/2,h-l/2),(1,l/2-h,l/2),(-1,-h/2,h/2)])
        # x in all cubes
        for comb in itertools.product(*ivs):
            assert all(a<x[i]<=b for i,(s,a,b) in enumerate(comb)), (x,comb)
            assert abs(comb[0][2]-comb[0][1]-h)<1e-9
        # identity at random points y
        Y=rng.uniform(-2*h,2*h,size=(300,n))
        P=np.ones(300,int)
        for i in range(n):
            u=sum(s*ind(Y[:,i],a,b) for s,a,b in ivs[i]); P*=u
        Q=np.all((Y>-l/2)&(Y<=l/2),axis=1).astype(int)
        E=P-Q; m=np.max(np.abs(Y),axis=1)
        assert np.all((E==0)|((m>=h/2)&(m<=h+l/2))), "E support"
    return True
def checkB(n,trials=300):
    worst=np.inf
    for _ in range(trials):
        k=rng.integers(0,n); Z=set(rng.choice(n,size=k,replace=False).tolist()) if k<n else set()
        W=[i for i in range(n) if i not in Z]
        if not W: continue
        v=np.zeros(n); v[W]=rng.uniform(0.05,1,size=len(W))
        vmax,vmin=v[W].max(),v[W].min()
        h=rng.uniform(vmax,1+vmin)
        eps=1e-3
        vp={i:min(1.0,v[i]+eps*rng.random()) for i in W}; vm={i:v[i]-eps*rng.random()-1e-9 for i in W}
        Y=rng.uniform(-1,1,size=(400,n))
        # add points close to the boxes
        for I in itertools.chain.from_iterable(itertools.combinations(W,r) for r in range(len(W)+1)):
            c=np.array([0.0 if i in Z else ((v[i]-h) if i in I else v[i]) for i in range(n)])
            Y=np.vstack([Y,c+rng.uniform(-eps,eps,size=(20,n))])
        G=np.zeros(len(Y),int)
        for th in itertools.product([1,-1],repeat=len(W)):
            sgn=int(np.prod(th)); inside=np.ones(len(Y),bool)
            for t,i in zip(th,W):
                b=vp[i] if t==1 else vm[i]; inside&=(Y[:,i]>=b-h)&(Y[:,i]<=b)
            for i in Z: inside&=np.abs(Y[:,i])<=h/2
            G+=sgn*inside
        B=np.zeros(len(Y),int)
        for r in range(len(W)+1):
            for I in itertools.combinations(W,r):
                inside=np.ones(len(Y),bool)
                for i in W:
                    if i in I: inside&=(Y[:,i]>=vm[i]-h)&(Y[:,i]<vp[i]-h)
                    else: inside&=(Y[:,i]>vm[i])&(Y[:,i]<=vp[i])
                for i in Z: inside&=np.abs(Y[:,i])<=h/2
                B+=(-1)**r*inside
        assert np.array_equal(G,B)
        rho0=sum(v[i]**2 for i in W)
        gap=min(abs(sum(v[i]**2 for i in W if i not in I)+sum((h-v[i])**2 for i in I)-rho0)
                for r in range(1,len(W)+1) for I in itertools.combinations(W,r))
        worst=min(worst,gap)
    return worst
for n in (1,2,3,4): print('A n=%d'%n, checkA(n))
for n in (1,2,3,4): print('B n=%d smallest gap |rho_I-rho_0| = %.2e'%(n,checkB(n)))
