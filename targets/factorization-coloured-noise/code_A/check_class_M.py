# Curated by Paata Ivanisvili
"""Exact check of the two-replica identity of constructor_A2.md (class M): atoms (k,i) with supports J_{k,i} = {k-i-1..k+i+1},
i = 0,1, functions of independent slices U_j; supports stick out of [1,N]. All means are computed by exact summation over the slices."""
import itertools, numpy as np
rng=np.random.default_rng(5); q=2; I=2
def run(N,B,B2):
    lo,hi=1-I, N+I                       # slices lo..hi
    S=list(range(lo,hi+1)); ns=len(S); grid=np.array(list(itertools.product(range(q),repeat=ns)))
    atoms=[(k,i) for k in range(1,N+1) for i in range(I)]
    supp={(k,i):range(k-i-1,k+i+2) for k,i in atoms}
    def rnd(k,i):
        idx=[S.index(j) for j in supp[k,i]]; tab=np.exp(0.6*rng.normal(size=(q,)*len(idx)))
        return tab[tuple(grid[:,c] for c in idx)]
    E={a:rnd(*a) for a in atoms if a[0] in B}; F={a:rnd(*a) for a in atoms if a[0] in B2}
    ph={k:np.prod([E[k,i].mean() for i in range(I)]) if k in B else 1.0 for k in range(1,N+1)}
    pf={k:np.prod([F[k,i].mean() for i in range(I)]) if k in B2 else 1.0 for k in range(1,N+1)}
    eta={a:E[a]/E[a].mean()-1 for a in E}; zet={a:F[a]/F[a].mean()-1 for a in F}
    tr={a:[j for j in supp[a] if 1<=j<=N] for a in atoms}
    def A(e,p,a,b):
        if b<a: return 1.0
        f=np.ones(len(grid))
        for al in e:
            if a<=al[0]<=b and tr[al][0]>=a and tr[al][-1]<=b: f=f*(1+e[al])
        return f.mean()*np.prod([p[k] for k in range(a,b+1)])
    def prod(e,T):
        f=np.ones(len(grid))
        for al in T: f=f*e[al]
        return f
    def D(a,b):
        X=[al for al in eta if a<=al[0]<=b and tr[al][0]>=a and tr[al][-1]<=b]; Y=[al for al in zet if a<=al[0]<=b and tr[al][0]>=a and tr[al][-1]<=b]
        s=0.0
        for mx in range(2**len(X)):
            TX=[X[c] for c in range(len(X)) if mx>>c&1]; PX=prod(eta,TX); mX=PX.mean(); cx={i for al in TX for i in range(tr[al][0],tr[al][-1])}
            for my in range(2**len(Y)):
                TY=[Y[c] for c in range(len(Y)) if my>>c&1]
                cv=cx|{i for al in TY for i in range(tr[al][0],tr[al][-1])}
                if len(cv)<b-a: continue
                PY=prod(zet,TY); s+=(PX*PY).mean()-mX*PY.mean()
        return s*np.prod([ph[k]*pf[k] for k in range(a,b+1)])
    T={(a,b):D(a,b) for a in range(1,N+1) for b in range(a,N+1)}
    def rec(st):
        s=A(eta,ph,st,N)*A(zet,pf,st,N)
        for a in range(st,N+1):
            pre=A(eta,ph,st,a-1)*A(zet,pf,st,a-1)
            for b in range(a,N+1): s+=pre*T[a,b]*rec(b+1)
        return s
    f=np.ones(len(grid))
    for a in E: f=f*E[a]
    for a in F: f=f*F[a]
    return f.mean(),rec(1)
w=0
for N,B,B2 in ((2,{1,2},{1,2}),(3,{1,2,3},{1,2,3}),(3,{1,2,3},{1,3}),(4,{1,2,3,4},{1,4}),(4,{1,2},{1,2,3,4})):
    l,r=run(N,B,B2); w=max(w,abs(l/r-1)); print(N,B,B2,'relative error %.1e'%abs(l/r-1))
print('class M, two-replica identity: largest relative error %.1e'%w)
