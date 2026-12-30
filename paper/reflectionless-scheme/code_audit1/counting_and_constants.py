# Curated by Paata Ivanisvili
# small tests for the paper reflectionless-scheme: the decay (6.3) on 120 random trees, the index step in Corollary 5.2, the choice of N in Section 6.1
import numpy as np, math
rng=np.random.default_rng(0)
# 1. counting: random trees, each cell has 4 children of equal mass, N, bad cells at random, F(T)=a random descendant N generations younger
def sim(N,gen,pbad,seed):
    r=np.random.default_rng(seed); b=4
    lev=[np.zeros(b**g,dtype=bool) for g in range(gen+1)]
    for g in range(gen+1): lev[g]=r.random(b**g)<pbad
    F=[None]*(gen+1)
    for g in range(gen+1-N): F[g]=np.arange(b**g)*b**N+r.integers(0,b**N,b**g)
    # below S=root (generation 0): W_m = cells of generation m, Q^(0..m-1) not bad, Q^(i-N)!=F(Q^(i)) for N<=i<=m-1
    ok=np.ones(1,dtype=bool); w=[]
    alive=[None]*(gen+1)
    for m in range(1,gen+1):
        idx=np.arange(b**m); good=np.ones(b**m,dtype=bool)
        for i in range(0,m):
            a=idx//b**i; good&=~lev[m-i][a]
        for i in range(N,m):
            T=idx//b**i; a=idx//b**(i-N); good&=(F[m-i][T]!=a)
        w.append(good.mean())
    return np.array(w)
for N in (1,2):
    worst=0
    for s in range(20):
        for p in (0,0.05,0.2):
            w=sim(N,7,p,s); k=4.0**-N
            for m in range(N,len(w)): 
                assert w[m]<=(1-k)*w[m-N]+1e-12
            worst=max(worst,w.sum()/(N/k))
    print("counting N=%d ok, sum w/(N/kappa) max %.3f"%(N,worst))
# 2. index step of Corollary 5.2
bad=0
for _ in range(200000):
    s=1.0; A=2+rng.exponential(3); i=int(np.ceil(np.log2(4*A)-1))+rng.integers(0,6); ri=2.0**(-i-1)
    if ri>=s/(4*A): continue
    rho=ri*np.exp(rng.random()*np.log(A)) if rng.random()<.9 else ri
    ks=[k for k in range(i) if rho<=2.0**(-k-1)<=2*rho*(1+1e-12)]
    if not ks or rho>=s/4: bad+=1
print("index step failures",bad)
# 3. constants of 6.1
c1,C1=1/6,3
for lam in (0.24,0.1,0.001):
    N=math.ceil(math.log(4*C1/(lam*c1),4)); print("lambda",lam,"N",N,"C1 4^-N<=lam c1/4:",C1*4.0**-N<=lam*c1/4)
