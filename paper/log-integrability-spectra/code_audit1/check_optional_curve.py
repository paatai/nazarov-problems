# optional remark: the curve (x,x^2,...,x^s) over F_{n^l}, n > s prime, is a B_s-set in Z^{sl}; size of the greedy code
import itertools
def field(n,l):
    if l==1: return lambda a,b:((a[0]*b[0])%n,)
    for low in itertools.product(range(n),repeat=l):
        if all((x**l+sum(low[i]*x**i for i in range(l)))%n for x in range(n)): break   # irreducible for l=2,3
    def mul(a,b):
        t=[0]*(2*l-1)
        for i,u in enumerate(a):
            for j,v in enumerate(b): t[i+j]=(t[i+j]+u*v)%n
        for d in range(2*l-2,l-1,-1):
            c=t[d]; t[d]=0
            for i in range(l): t[d-l+i]=(t[d-l+i]-c*low[i])%n
        return tuple(t[:l])
    return mul
for s,n,l in ((3,5,1),(3,5,2),(3,7,1),(3,7,2),(4,5,1),(4,7,1),(4,5,2),(5,7,1),(3,3,2)):
    mul=field(n,l); G=[]
    for x in itertools.product(range(n),repeat=l):
        v=(); y=x
        for j in range(s):
            v+=y; y=mul(y,x)
        G.append(v)
    seen=set(); ok=True
    for t in itertools.combinations_with_replacement(G,s):
        k=tuple(map(sum,zip(*t)))
        if k in seen: ok=False; break
        seen.add(k)
    r=s*l
    for kap in (.1,.3):
        F=[]
        for a in G:
            if all(sum(u!=v for u,v in zip(a,b))>=kap*r for b in F): F.append(a)
        assert len(F)>=n**(r/s)*(2*n**kap)**(-r)
    print('s=%d n=%d l=%d: B_s %s'%(s,n,l,ok), '(n>s)' if n>s else '(n<=s, hypothesis violated)')
