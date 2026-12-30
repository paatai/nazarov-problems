# Curated by Paata Ivanisvili
# N203, paper audit 1: Section 5.5. (1) sum over all families of m copies = sum over types of merged features, with coincidences;
# (2) Lemma 5.5 (heights); (3) statement on the parameters (at most one factor from each copy, at most one link).
import numpy as np, itertools, math
rng=np.random.default_rng(3)
def types(k,m):
    """weak orders of m increasing k-tuples: maps (copy,index)->rank, ranks 0..v-1 all used"""
    for v in range(1,k*m+1):
        S=list(itertools.combinations(range(v),k))
        for ch in itertools.product(S,repeat=m):
            if set().union(*map(set,ch))==set(range(v)): yield v,ch
err=0; hmax=0; nt=0; bad=0
for trial in range(60):
    k=int(rng.integers(1,4)); m=int(rng.integers(1,5))
    if k*m>8 or (k==3 and m>2): continue
    n=int(rng.integers(3,7 if k*m<=6 else 5)); y=rng.integers(0,2,n)
    a=10**rng.uniform(-1.5,.7,(m,k-1)); ph=rng.uniform(-3,3,(m,k-1)); z=np.exp(-a+1j*ph)
    b=10**rng.uniform(-1.5,.3); zeta_arg=rng.uniform(-3,3,m)          # links zeta_r=exp(-r b + i arg), r=1..m-1, in sorted order
    zeta=[None]+[np.exp(-r*b+1j*zeta_arg[r]) for r in range(1,m)]
    direct=np.zeros(n+1,complex)
    tup=list(itertools.combinations(range(1,n+1),k))
    for fam in itertools.product(tup,repeat=m):
        w=1
        for r in range(m):
            for h in range(k): w*=y[fam[r][h]-1]
            for h in range(k-1): w*=z[r][h]**(fam[r][h+1]-fam[r][h])
        if w==0: continue
        e=sorted(f[-1] for f in fam)
        for r in range(1,m): w*=zeta[r]**(e[r]-e[r-1])
        direct[e[-1]]+=w
    merged=np.zeros(n+1,complex)
    Hf=max(np.prod(1+1/a[r]) if k>1 else 1 for r in range(m))
    for v,ch in types(k,m):
        nt+=1; order=sorted(range(m),key=lambda r:ch[r][-1]); par=np.ones(max(v-1,0),complex); A=np.zeros(max(v-1,0)); fac=[[] for _ in range(v-1)]
        for r in range(m):
            for h in range(k-1):
                for g in range(ch[r][h],ch[r][h+1]): par[g]*=z[r][h]; A[g]+=a[r][h]; fac[g].append(('c',r))
        for s in range(1,m):
            for g in range(ch[order[s-1]][-1],ch[order[s]][-1]): par[g]*=zeta[s]; A[g]+=s*b; fac[g].append(('l',0))
        for f in fac:
            if not f or len(set(f))!=len(f): bad+=1
        H=np.prod(1+1/A) if v>1 else 1; prod=np.prod([np.prod(1+1/a[r]) if k>1 else 1 for r in range(m)])*(1+1/b)**(m-1); hmax=max(hmax,H/prod)
        for I in itertools.combinations(range(1,n+1),v):
            if all(y[i-1] for i in I): merged[I[-1]]+=np.prod([par[g]**(I[g+1]-I[g]) for g in range(v-1)]) if v>1 else 1
    err=max(err,np.abs(direct-merged).max()/max(1e-12,np.abs(direct).max()))
print('merged features: relative error %.1e; %d types; gaps without a factor or with two factors of one copy/two links: %d'%(err,nt,bad))
print('Lemma 5.5: max of H(merged)/(product over all edges) = %.4f (<= 1)'%hmax)
