# Curated by Paata Ivanisvili
# Method 1: exact counts N_n by exact arithmetic in Z[theta] (integer coordinates in the basis 1, theta, theta^2,...), level by level with removal of duplicates.
# All sums are multiplied by theta^{p q n}; then only non-negative powers of theta occur. The minimal polynomial is irreducible (no rational root), so
# different coordinate vectors are different real numbers.
import itertools, sys
from fractions import Fraction as F
def powers(mon,M):               # mon = [c0,..,c_{D-1}]: theta^D = -(c0+...+c_{D-1} theta^{D-1})
    D=len(mon); v=[1]+[0]*(D-1); out=[tuple(v)]
    for _ in range(M):
        top=v[-1]; v=[0]+v[:-1]; v=[v[i]-top*mon[i] for i in range(D)]; out.append(tuple(v))
    return out
def run(name,p,q,mon,n,claim,lo):
    D=len(mon)
    for x in (1,-1):              # monic with constant term +-1: a rational root would be +-1
        assert x**D+sum(c*x**i for i,c in enumerate(mon))!=0
    P=powers(mon,p*q*n)
    add=lambda u,v:tuple(a+b for a,b in zip(u,v)); sub=lambda u,v:tuple(a-b for a,b in zip(u,v))
    seq=[]
    for m in range(1,n+1):        # N_m, computed from its own definition
        E=p*q*m; S={(0,)*D}
        for k in range(m):
            e=E-p*q*k
            gens=[sub(P[e-p*i],P[e-p*(i+1)]) for i in range(q)]+[sub(P[e-q*i],P[e-q*(i+1)]) for i in range(p)]
            for g in gens: S|={add(s,g) for s in S}
        seq.append(len(S))
    # rational lower bound lo < theta : polynomial negative at lo and lo > 1, theta the largest real root
    val=lo**D+sum(c*lo**i for i,c in enumerate(mon)); assert val<0
    ok=seq[-1]==claim and F(seq[-1])<lo**(p*q*n)
    print(f"{name}: (p,q)=({p},{q}) N_1..N_{n} = {seq}; claimed N_{n}={claim}; theta^(pqn) > {float(lo**(p*q*n)):.3f}; equal and N_n < r^-n: {ok}")
    # d_a+d_b>1 <=> 2^(p+q) > theta^(pq);  (2^(p+q)-1) r > 1 <=> theta^(pq) < 2^(p+q)-1 : use a rational upper bound
    hi=lo+F(1,1000); assert hi**D+sum(c*hi**i for i,c in enumerate(mon))>0
    print("    theta in (%s,%s), theta^(pq) < %.4f < 2^(p+q)-1 = %d : %s ; theta^-p<1/2 and theta^-q<1/2: %s"%(lo,hi,float(hi**(p*q)),2**(p+q)-1,hi**(p*q)<2**(p+q)-1, lo**min(p,q)>2))
run("(i)  ",1,2,[1,-3],4,2145,F(2618,1000))
run("(ii) ",1,2,[-1,-1,-2],6,71873,F(2546,1000))
run("(iii)",3,4,[-1,0,-1],3,832499,F(1465,1000))
run("(iv) ",2,5,[-1,-1],2,12249,F(1618,1000))
