# Curated by Paata Ivanisvili
# Check of the recursion in the proof of Proposition O3' (model M', shared offsets), depth b = 2, by brute force.
# Root R: shift Y_R = Y'_R - floor(N2/2) + floor(w2/2), Y'_R ~ Bin(N2,1/2); two children u, u' at labels h2, h2+D2.
# Children shifts Y_u = V + H_u - floor(M1/2) - floor(N1/2) + floor(w1/2), V ~ Bin(M1,1/2), H ~ Bin(N1,1/2).
# Each child has two leaf children at labels h1, h1+D1. Leaf negativity n = (1 - t)/2.
# Compare c(S) = E[prod n | tau=+1] - E[prod n | tau=-1] with the recursion formula.
import itertools, random
from math import comb
def binom(N): return [comb(N,k)/2**N for k in range(N+1)]
def make(sig):
    L=len(sig)
    s=lambda z: sig[z] if 0<=z<L else 0
    c=lambda z: abs(s(z))
    return s,c
random.seed(1)
for trial in range(40):
    L1=random.choice([3,4]); L2=random.choice([3,4])
    sig1=[random.choice([-1,0,1]) for _ in range(L1)]; sig2=[random.choice([-1,0,1]) for _ in range(L2)]
    if not any(sig1) or not any(sig2): continue
    s1,c1=make(sig1); s2,c2=make(sig2)
    N1,M1,N2=random.randint(2,5),random.randint(0,4),random.randint(2,5)
    w1,w2=12,12
    D1,D2=random.randint(1,3),random.randint(1,3)
    h1,h2=w1//2+random.randint(-1,2),w2//2+random.randint(-1,2)   # labels near the motifs
    pN1,pM1,pN2=binom(N1),binom(M1),binom(N2)
    off1=-(M1//2)-(N1//2)+(w1//2); off2=-(N2//2)+(w2//2)
    # brute force
    def E_prod(tau):
        tot=0.0
        for yr in range(N2+1):
            YR=yr+off2
            tu=[1-c2(h-YR)+s2(h-YR)*tau for h in (h2,h2+D2)]
            for v in range(M1+1):
                for hu in range(N1+1):
                    for hu2 in range(N1+1):
                        w=pN2[yr]*pM1[v]*pN1[hu]*pN1[hu2]
                        prod=1.0
                        for t,H in zip(tu,(hu,hu2)):
                            Y=v+H+off1
                            for h in (h1,h1+D1):
                                tl=1-c1(h-Y)+s1(h-Y)*t
                                prod*= (1-tl)/2
                        tot+=w*prod
        return tot
    cS=E_prod(1)-E_prod(-1)
    # recursion
    A1=lambda y: 0.25*(c1(h1-y)*c1(h1+D1-y)+s1(h1-y)*s1(h1+D1-y))
    B1=lambda y: -0.25*(c1(h1-y)*s1(h1+D1-y)+s1(h1-y)*c1(h1+D1-y))
    kBB=0.0; kAB=0.0
    for v in range(M1+1):
        for a in range(N1+1):
            for b_ in range(N1+1):
                w=pM1[v]*pN1[a]*pN1[b_]
                kBB+=w*B1(v+a+off1)*B1(v+b_+off1)
                kAB+=w*A1(v+a+off1)*B1(v+b_+off1)
    EB2=0.0
    for yr in range(N2+1):
        xi=h2-(yr+off2)
        B2=(kAB+kBB)*(s2(xi)+s2(xi+D2))-kBB*(c2(xi)*s2(xi+D2)+s2(xi)*c2(xi+D2))
        EB2+=pN2[yr]*B2
    print('trial %d: brute force c(S) = %+.12f   recursion 2E[B_2] = %+.12f   diff %.1e' % (trial,cS,2*EB2,abs(cS-2*EB2)))
