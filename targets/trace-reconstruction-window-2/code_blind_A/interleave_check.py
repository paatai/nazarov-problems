# Curated by Paata Ivanisvili
# brute-force check of Step 5 (merging of m copies of an order-k feature along interleavings), exact enumeration on short words
import itertools, random, cmath
random.seed(3)
def weak_orders(m,k):
    # rank vectors r[c][h], strictly increasing in h for each copy c, using all ranks 0..v-1
    N=m*k
    for v in range(k,N+1):
        rows=list(itertools.combinations(range(v),k))
        for R in itertools.product(rows,repeat=m):
            if set(x for row in R for x in row)==set(range(v)): yield v,R
def run(n,m,k):
    word=[random.randint(0,1) for _ in range(n)]
    lists=[[cmath.rect(random.uniform(.3,.9),random.uniform(-3,3)) for _ in range(k-1)] for _ in range(m)]
    zeta=[cmath.rect(random.uniform(.3,.9),random.uniform(-3,3)) for _ in range(m-1)]
    out=cmath.rect(random.uniform(.3,.9),random.uniform(-3,3)); d=2
    tup=list(itertools.combinations(range(1,n+1),k))
    # direct: sum over m-tuples of k-tuples; copies are renumbered by end points (ties: stable)
    direct=0
    for T in itertools.product(tup,repeat=m):
        if not all(word[i-1] for t in T for i in t): continue
        w=1
        for c,t in enumerate(T):
            for h in range(k-1): w*=lists[c][h]**(t[h+1]-t[h])
        e=sorted(t[-1] for t in T)
        for r in range(m-1): w*=zeta[r]**(e[r+1]-e[r])
        w*=out**(e[-1]-d); direct+=w
    merged=0;cnt=0
    for v,R in weak_orders(m,k):
        cnt+=1
        edges=[]
        for c,row in enumerate(R):
            for h in range(k-1): edges.append((row[h],row[h+1],lists[c][h]))
        e=sorted(row[-1] for row in R)
        for r in range(m-1):
            if e[r]<e[r+1]: edges.append((e[r],e[r+1],zeta[r]))
        zz=[]
        for a in range(v-1):
            z=1;c=0
            for (p,q,x) in edges:
                if p<=a<q: z*=x;c+=1
            assert c>=1 and c<=m+1
            zz.append(z)
        assert e[-1]==v-1
        for I in itertools.combinations(range(1,n+1),v):
            if not all(word[i-1] for i in I): continue
            w=out**(I[-1]-d)
            for a in range(v-1): w*=zz[a]**(I[a+1]-I[a])
            merged+=w
    return abs(direct-merged),cnt
for (n,m,k) in [(6,2,2),(7,2,3),(5,3,2),(5,4,1),(6,3,1)]:
    print((n,m,k),max(run(n,m,k)[0] for _ in range(5)),'interleavings',run(n,m,k)[1],'bound (mk)^(mk)',(m*k)**(m*k))
