# Curated by Paata Ivanisvili
# N203, paper audit 1: Lemma 2.1 (transfer) and identity (2.2) on small words, exact means E_x T_I; also for very small and very large q.
import numpy as np, itertools, math
from math import comb
rng=np.random.default_rng(11)
def means(x,k,q):
    n=len(x); p=1-q; ones=[i for i in range(1,n+1) if x[i-1]]; R={I:0.0 for I in itertools.combinations(range(1,n+1),k)}
    B=lambda N,j: comb(N,j)*p**j*q**(N-j)
    for i in itertools.combinations(ones,k):
        gaps=[i[0]-1]+[i[r+1]-i[r]-1 for r in range(k-1)]
        for j in itertools.product(*[range(g+1) for g in gaps]):
            l=[j[0]+1]
            for r in range(1,k): l.append(l[-1]+j[r]+1)
            R[tuple(l)]+=p**k*np.prod([B(g,a) for g,a in zip(gaps,j)])
    return R
worst=-1e9; iderr=0; cnt=0
for t in range(1500):
    n=int(rng.integers(2,8)); k=int(rng.integers(1,min(n,3)+1)); x=rng.integers(0,2,n); y=rng.integers(0,2,n)
    if (x==y).all(): continue
    q=float(rng.choice([1e-6,1e-3,.05,.3,.5,.7,.9,.99,.999])); p=1-q
    mx,my=means(x,k,q),means(y,k,q); D={I:my[I]-mx[I] for I in mx}; eps=max(map(abs,D.values()))
    # random Z* : near the circle with bounded kappa, or anywhere in the disc
    w=10**rng.uniform(-3,1.5,k)*np.exp(0j)+1j*rng.normal(size=k)*10**rng.uniform(-2,1,k); Z=(w-1)/(w+1); kap=w.real.min()
    F=0
    for i in itertools.combinations(range(1,n+1),k):
        c=int(all(y[a-1] for a in i))-int(all(x[a-1] for a in i))
        if c: F+=c*Z[0]**i[0]*np.prod([Z[r]**(i[r]-i[r-1]) for r in range(1,k)])
    u=(Z-q)/p; G=sum(d*u[0]**(I[0]-1)*np.prod([u[r]**(I[r]-I[r-1]-1) for r in range(1,k)]) for I,d in D.items())
    sc=sum(abs(d)*abs(u[0])**(I[0]-1)*np.prod([abs(u[r])**(I[r]-I[r-1]-1) for r in range(1,k)]) for I,d in D.items())*np.prod(abs(Z))+1e-300
    iderr=max(iderr,abs(np.prod(Z)*G-p**k*F)/max(sc,p**k*abs(F),1e-12))
    if abs(F)<1e-13: continue
    a=-math.log(abs(F)); W=-np.log(1-abs(Z)).sum(); rhs=14*(1+q/(p*kap))*(a+k+W); worst=max(worst,-math.log(eps)/rhs); cnt+=1
print('pairs tested',cnt,'| max of log(1/eps)/bound = %.4f (Lemma 2.1 says <= 1)'%worst,'| identity (2.2): relative error %.1e'%iderr)
