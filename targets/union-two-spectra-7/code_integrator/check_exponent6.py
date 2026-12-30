# Curated by Paata Ivanisvili
# N132, integrator: exact check of Proposition 1.3 (exponent 6) of paper/zygmund-union-lambda-q in F_p^3 (indices i as labels) and of the count in Z.
from collections import Counter
from itertools import product
for p in (11,13,17):
    N=(p-1)//2; C=range(1,N+1)
    V={c:[(s,(c*s-3*s*s)%p,(c*s*s-2*s**3)%p) for s in range(p)] for c in C}; U={c:[((-t)%p,(c*t+3*t*t)%p,(c*t*t+2*t**3)%p) for t in range(p)] for c in C}
    sub=lambda a,b:tuple((x-y)%p for x,y in zip(a,b)); add=lambda *a:tuple(sum(x)%p for x in zip(*a))
    m=Counter(sub(v,u) for c in C for v in V[c] for u in U[c]); S={(x,y,(x*y+x**3)%p) for x in range(p) for y in range(p)}
    ok1=set(m)<=S and min(m[k] for k in S)>=N-1 and max(m.values())<=2*N
    res=[]
    for F in (V,U):
        same=Counter(sub(a,b) for c in C for a in F[c] for b in F[c] if a!=b); diff=max(max(Counter(sub(a,b) for a in F[c] for b in F[d]).values()) for c in C for d in C if c!=d)
        three=0
        for c,d,e in product(C,repeat=3):
            if c<=d<=e: three=max(three,max(Counter(add(a,b,g) for a in F[c] for b in F[d] for g in F[e]).values()))
        res.append((max(same.values()),diff,three))
    psi=lambda z:z[0]+8*p*z[1]+64*p*p*z[2]
    mz=Counter(psi(v)-psi(u) for c in C for v in V[c] for u in U[c]); g2=sum(t*t for t in mz.values())/(2*p*N)**2
    print(p,'common differences ok:',ok1,' (same class, different classes, three elements) for V, U:',res,' ||g||^2 in Z =',round(g2,4),'>=',round((1-1/N)**2/32,4))
