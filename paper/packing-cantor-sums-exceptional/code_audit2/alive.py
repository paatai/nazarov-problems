# Curated by Paata Ivanisvili
# Theorem 1.6 of paper/packing-cantor-sums-exceptional, numerically: j is alive at n iff n-j <= D(j), where D(j) is the largest depth m
# for which some M-sparse configuration is near-coincident at (j,k) (truncation remark of Section 8). Histogram of #alive at n in (N,2N].
import numpy as np, itertools, math
from fractions import Fraction
def sparse(x,L,M):            # values and largest digit index of 1+sum of at most M terms +-x^i, 1<=i<=L
    out=[(1.0,0)]
    for r in range(1,M+1):
        for I in itertools.combinations(range(1,L+1),r):
            for e in itertools.product((1,-1),repeat=r): out.append((1+sum(s*x**i for s,i in zip(e,I)),I[-1]))
    return np.array([o[0] for o in out]),np.array([o[1] for o in out])
def run(p,q,M,J,mmax):        # a=1/p, b=1/q, lambda=1
    a,b=1/p,1/q; al=math.log(p)/math.log(q); W=((1-2*a)/2,2/(1-2*b)); mp=[math.ceil(m*al-1e-12) for m in range(mmax+1)]
    u,iu=sparse(a,mmax,M); v,iv=sparse(b,mp[mmax],M); U=(1-a)*u; V=(1-b)*v; o=np.argsort(V); Vs=V[o]; ivs=iv[o]
    D=np.zeros(J,int); lp,lq=math.log(p),math.log(q)
    for j in range(J):
        k0=int(j*lp/lq)
        for k in range(max(0,k0-3),k0+4):
            l=float(Fraction(p**j,q**k))
            if not W[0]<=l<=W[1]: continue
            m=D[j]+1
            while m<=mmax:
                t=3*a**m+a**(m+1)+l*b**(mp[m]+1); ok=iu<=m; lo=np.searchsorted(Vs,(U[ok]-t)/l); hi=np.searchsorted(Vs,(U[ok]+t)/l)
                if not any((ivs[x:y]<=mp[m]).any() for x,y in zip(lo,hi) if y>x): break
                D[j]=m; m+=1
    al_n=np.zeros(J,int)
    for j in range(J): al_n[j+1:min(J,j+D[j]+1)]+=1
    print('a=1/%d b=1/%d M=%d: max D=%d (cap %d); quantiles 50/90/99/100%% of #alive:'%(p,q,M,D.max(),mmax),
      {N:tuple(int(z) for z in np.quantile(al_n[N+1:2*N+1],(.5,.9,.99,1))) for N in (125,250,500,999) if 2*N<J})
run(4,5,1,2000,16); run(4,5,2,2000,12); run(8,3,1,2000,12); run(4,9,2,1001,12)
