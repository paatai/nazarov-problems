# Curated by Paata Ivanisvili
# Small tests of the deterministic / probabilistic lemmas of constructor_B.md
import numpy as np, math, itertools
rng=np.random.default_rng(7)
# T1: (A.2) for independent selectors (equality case of (A.1)): Monte Carlo against the bound
worst=0
for trial in range(200):
    n=rng.integers(50,400); beta=rng.uniform(0.2,0.8); q=n**(-beta)
    om=1.0; W=rng.random(n)**rng.uniform(0.5,6); w=W.sum(); x=rng.uniform(1.5,8)*w*q
    sims=(rng.random((4000,n))<q) @ W
    emp=np.mean(sims>=x); bd=(math.e*w*q/x)**(x/om)
    if bd<1: worst=max(worst,(emp-3*math.sqrt(emp/4000+1e-12))/bd)
print("T1 (A.2): max (empirical-3sd)/bound =",round(worst,3))
# T2: packing claim in Lemma 1: connected graph with degrees<=N, #D>=v => at least #D/(v^2 N) disjoint connected v-sets (greedy maximal family)
def greedy(adj,v):
    left=set(range(len(adj))); k=0
    while True:
        found=None; seen=set()
        for s in list(left):
            if s in seen: continue
            comp=[s]; cs={s}; i=0
            while i<len(comp):
                for y in adj[comp[i]]:
                    if y in left and y not in cs: cs.add(y); comp.append(y)
                i+=1
            seen|=cs
            if len(comp)>=v: found=comp[:v]; break
        if found is None: return k
        # BFS prefix is connected
        left-=set(found); k+=1
bad=0; mn=9
for trial in range(300):
    N=int(rng.integers(2,7)); v=int(rng.integers(2,6)); D=int(rng.integers(v,200))
    adj=[[] for _ in range(D)]
    for i in range(1,D):
        c=[j for j in range(i) if len(adj[j])<N-(0 if j else 0)]
        c=[j for j in c if len(adj[j])<N]; j=int(rng.choice(c)) if rng.random()<0.5 else c[0]
        adj[i].append(j); adj[j].append(i)
    k=greedy(adj,v); mn=min(mn,k/(D/(v*v*N)))
print("T2 Lemma 1 packing: min (number found)/(#D/(v^2N)) =",round(mn,3))
# T3: kernel
def kernel(Q,kap):
    H={0}; L=0
    while True:
        # H_{L+1} = H_L + {0,1}-combinations
        H2=set(H)
        for r in Q: H2|={h+r for h in H2}
        if len(H2)<=(1+kap)*len(H): break
        H=H2; L+=1
    from collections import Counter
    m=min(sum(1 for h in H if h-r in H)/len(H) for r in Q)
    return L,len(H),m
for Q in ([1],[1,-1],[1,-1,7,-7],[3,-3,5,-5,11,-11]):
    for kap in (0.5,0.2): print("T3 kernel",Q,kap,"L,#H,min hatK on Q (>=1-kappa):",kernel(Q,kap))
