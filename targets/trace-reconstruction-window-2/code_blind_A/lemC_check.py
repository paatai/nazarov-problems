# Curated by Paata Ivanisvili
# sanity check of the generating identity and of the two pointwise bounds used for Lemma C (exhaustive over deletion patterns)
import itertools, random, cmath
random.seed(1)
def ET(x,q,k):
    n=len(x);p=1-q;T={}
    for mask in range(1<<n):
        tr=[x[i] for i in range(n) if mask>>i&1]; m=len(tr); pr=p**m*q**(n-m)
        for l in itertools.combinations(range(1,n+1),k):
            if l[-1]<=m and all(tr[a-1] for a in l): T[l]=T.get(l,0)+pr
    return T
worst=0;wr=9
for trial in range(60):
    n=random.randint(3,7);k=random.randint(1,min(3,n));q=random.uniform(.05,.95);p=1-q
    x=[random.randint(0,1) for _ in range(n)];y=[random.randint(0,1) for _ in range(n)]
    Tx,Ty=ET(x,q,k),ET(y,q,k)
    u=[cmath.rect(random.uniform(0,1),random.uniform(0,6.28)) for _ in range(k)]
    Z=[q+p*a for a in u]
    G=0
    for l in itertools.combinations(range(1,n+1),k):
        t=(Ty.get(l,0)-Tx.get(l,0))*u[0]**(l[0]-1)
        for r in range(1,k): t*=u[r]**(l[r]-l[r-1]-1)
        G+=t
    F=0
    for i in itertools.combinations(range(1,n+1),k):
        c=1;d=1
        for a in i: c*=y[a-1];d*=x[a-1]
        t=(c-d)*Z[0]**i[0]
        for r in range(1,k): t*=Z[r]**(i[r]-i[r-1])
        F+=t
    lhs=G
    for z in Z: lhs*=z
    worst=max(worst,abs(lhs-p**k*F))
    # 1-|u|^2 = 4(p Re w - q)/(p^2|w+1|^2)
    for zz,uu in zip(Z,u):
        w=(1+zz)/(1-zz); worst=max(worst,abs(1-abs(uu)**2-4*(p*w.real-q)/(p*p*abs(w+1)**2)))
print('max defect',worst)
