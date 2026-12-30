# Curated by Paata Ivanisvili
# Energy condition E(Z,K,eps) of the fifth paper for the pairs in reguli.py: random and structured subsets A', B'; largest value of (sum_{K<=nu<=n/K} nu^2)/n^2.
import itertools, random
from collections import Counter
rnd=random.Random(1)
def setup(p):
    V=list(itertools.product(range(p),repeat=4)); P1=[(1,c) for c in range(p)]+[(0,1)]; F=list(itertools.product(range(p),repeat=2))
    ten=lambda a,b:(a[0]*b[0]%p,a[0]*b[1]%p,a[1]*b[0]%p,a[1]*b[1]%p); add=lambda u,w:tuple((x+y)%p for x,y in zip(u,w))
    cos=lambda S:{frozenset(add(v,w) for w in S) for v in V}
    return V,[A for a in P1 for A in cos([ten(a,f) for f in F])],[B for b in P1 for B in cos([ten(f,b) for f in F])]
def value(A,B,K):                      # A: set of (x,L), B: set of (x,M)
    by={}; 
    for x,M in B: by.setdefault(x,[]).append(M)
    nu=Counter((L,M) for x,L in A for M in by.get(x,())); n=max(len(A),len(B)); return sum(v*v for v in nu.values() if K<=v<=n/K)/n**2
for p in (3,5,7):
    V,Ls,Ms=setup(p); inc1=[(x,i) for i,L in enumerate(Ls) for x in L]; inc2=[(x,j) for j,M in enumerate(Ms) for x in M]; best=0
    for t in range(60 if p<7 else 15):
        X=set(rnd.choice([V,list(Ls[0]),list(Ls[0]|Ls[1]),rnd.sample(V,max(4,len(V)//rnd.choice([1,3,10,30])))])); l=set(rnd.sample(range(len(Ls)),max(1,len(Ls)//rnd.choice([1,2,5,20,len(Ls)])))); m=set(rnd.sample(range(len(Ms)),max(1,len(Ms)//rnd.choice([1,2,5,20,len(Ms)]))))
        A=[(x,i) for x,i in inc1 if x in X and i in l]; B=[(x,j) for x,j in inc2 if x in X and j in m]
        if A and B: best=max(best,value(A,B,2))
    print('p=%d: largest value found for K=2: %.3f; proved bound for all K: 4 delta+1/(delta K)^2, e.g. 5 K^(-1/2) with delta=K^(-1/2)'%(p,best))
