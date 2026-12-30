# Curated by Paata Ivanisvili
# paper audit 1 of zygmund-union-few-scales: attempts to refute the statements with small examples
import itertools, random, math, cmath
import numpy as np
random.seed(1); rng=np.random.default_rng(1)
def reps(A,B):
    d={}
    for a in A:
        for b in B: d[a-b]=d.get(a-b,0)+1
    return d
def R(L): return max([v for k,v in reps(L,L).items() if k!=0]+[0])
# (1) Prop 8.4: exhaustive search in Z: tilings K=V-U (bijective differences), pairwise condition (2); largest N
def good(V1,V2): return max(reps(V1,V2).values())<=1
def tilings(K):
    K=set(K); k0=min(K); out=[]
    # normalise max U = 0, then min V = k0 and V subset K
    KL=sorted(K)
    for r in range(1,len(K)+1):
        if len(K)%r: continue
        for V in itertools.combinations(KL,r):
            if V[0]!=k0: continue
            # U: determined greedily among subsets of {v-k}
            s=len(K)//r
            cand=[u for u in {V[0]-k for k in KL} if u<=0 and all(v-u in K for v in V)]
            for U in itertools.combinations(sorted(cand),s):
                if max(U)!=0: continue
                if len({v-u for v in V for u in U})==len(K): out.append((V,U))
    return out
best=0; ex=None; cnt=0
for size in (2,3,4,6,8,9):
    for _ in range(4000 if size>4 else 300):
        # random K built as V-U so that at least one tiling exists
        r=random.choice([d for d in range(1,size+1) if size%d==0])
        V=[0]+random.sample(range(1,16),r-1); U=[0]+[-x for x in random.sample(range(1,16),size//r-1)]
        K={v-u for v in V for u in U}
        if len(K)!=size: continue
        cnt+=1; T=tilings(K)
        # translations of (V_i,U_i) by the same vector do not matter for (1); (2) is translation invariant too
        n=len(T); adj=[[i!=j and good(T[i][0],T[j][0]) and good(T[i][1],T[j][1]) for j in range(n)] for i in range(n)]
        w=1 if n else 0
        for i in range(n):
            for j in range(i+1,n):
                if adj[i][j]:
                    w=max(w,2)
                    if any(adj[i][k] and adj[j][k] for k in range(j+1,n)): w=3
        if w>best: best=w; ex=(sorted(K),[T[i] for i in range(n)][:4])
print("Prop 8.4: sets K tested",cnt," largest family found N =",best,"(claimed <=2); example",ex)
# (2) Remark 5.3
bad=0
for _ in range(3000):
    X=random.sample(range(-9,10),random.randint(2,6)); c=random.randint(1,len(X)-1); A,B=X[:c],X[c:]
    sep=max(A)<min(B) or max(B)<min(A)
    rel=False
    for s in range(1,19):
        SA={0}; SB={0}
        for _s in range(s): SA={x+a for x in SA for a in A}; SB={x+b for x in SB for b in B}
        if SA&SB: rel=True; break
    bad+= (sep==rel)
print("Remark 5.3: violations",bad)
# (3) (6.2)-(6.4)
Psi=lambda z:1/3-8/9*z.real+8/9*(z*z).real
z=(rng.normal(size=400000)+1j*rng.normal(size=400000))*rng.choice([.2,.5,1,3],size=400000); X=np.maximum(2*np.abs(z)-1,0)
P=np.array(1/3-8/9*z.real+8/9*(z*z).real)
print("(6.3): min of Psi+8/9(X+X^2/4):",(P+8/9*(X+X*X/4)).min()," (6.4): max of |Psi-1|-8/9|z+1/2|(3/2+|z|):",(np.abs(P-1)-8/9*np.abs(z+.5)*(1.5+np.abs(z))).max())
# (4) graphs without 4-cycles, growth 10
def c4free(n,tries):
    adj=[set() for _ in range(n)]; E=[]
    for _ in range(tries):
        u,v=random.sample(range(n),2)
        if v in adj[u]: continue
        if any(len(adj[u]&adj[w])>=1 for w in adj[v] if w!=u): continue
        adj[u].add(v); adj[v].add(u); E.append((u,v))
    return E,adj
wb=0
for _ in range(40):
    n=random.randint(5,30); E,adj=c4free(n,600); r=[1+random.randint(0,3)]
    for _i in range(n-1): r.append(r[-1]*10+random.choice([0,0,1,7,r[-1]]))
    L1=[r[u]+r[v] for u,v in E]; L2=r; M=reps(L1,L2)
    ok=R(L1)<=1 and R(L2)<=1 and all(v<=1 for k,v in M.items() if k<0) and all(M.get(r[v],0)==len(adj[v]) for v in range(n))
    wb+= (not ok)
print("Example 5.2 / graph example: violations",wb)
