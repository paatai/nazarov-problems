# Curated by Paata Ivanisvili
"""Independent exact check of the certificate for order 14 (kernel of order 15, the first one in anc/certificates.json); it does not use anc/verify.py, only elementary functions of ../recheck.py.
 (C1), (C2);  Pi(z,T) = T Pi1(z,T) from (4.2);  D(z,T) = prod_{r=1..K} ((z-r)^2+T);  z_n = (n+15)/2.
 (i)   n = 0..12:  the numerator of  sum_{i>=0, n+2i<=25} (1/2)_i/i! Pi1(z_{n+2i},T)/D(z_{n+2i},T)  is > 0 on [0,oo)   (Bernstein coefficients);
 (ii)  Pi1(z_n,T) > 0 on [0,oo) for 13 <= n < n0;
 (iii) Pi1(z_n,T) > 0 for all n >= n0: [(9y+T)(3y^2+10T)]^k Pi1 with y = z-8 = (n0-1)/2+X has coefficients >= 0 and a positive constant term.
Here polynomials in tau = 2t with Gaussian integers are evaluated at 2z (integers), so no arithmetic of polynomials in two variables is used in (i), (ii)."""
import json,sys,os,time
from fractions import Fraction as Fr
from math import factorial,lcm
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'..'))
import recheck as R
def load(path):
    r=json.load(open(path))['positive'][0]; return r['s'],[(a,b,c,Fr(x)) for a,b,c,x in r['terms']]
def Pi1(terms,K,zz):
    """Pi1(z,T) at z = zz/2 as list of coefficients in y = tau^2 = 4T, times 4^(..): exact value Pi1 = sum p[k] y^k"""
    top=max(max(t[:2]) for t in terms); phi={-K:([1],[0])}
    for j in range(-K,top): phi[j+1]=R.lin(phi[j],zz+2*j,1)            # 2(z+j+it) = 2z+2j+i tau
    tot=[Fr(0)]
    for a,b,c,x in terms:
        if c>=0: continue
        w=x/factorial(-c-1)/2**(a+b+2*K)
        u=R.mult(phi[a][0],phi[b][0]); v=R.mult(phi[a][1],phi[b][1]); tot+=[Fr(0)]*(len(u)-len(tot))
        for k in range(len(u)): tot[k]+=w*(u[k]+v[k])
    assert all(q==0 for q in tot[1::2]) and tot[0]==0
    return [4*q for q in tot[2::2]]                                    # Pi = T Pi1, T = y/4
def main(path):
    t0=time.time(); s,terms=load(path); K=R.c12(s,terms); assert (s,K)==(15,11)
    print("(C1), (C2): OK; %d terms, K = %d"%(len(terms),K))
    # factors of D in y: (z-r)^2+T = ((2z-2r)^2+y)/4
    for n in range(13):
        idx=[n+2*i for i in range(20) if n+2*i<=25]; facs={}
        fl={}
        for N in idx:
            m={}
            for r in range(1,K+1): a=abs(N+s-2*r); m[a]=m.get(a,0)+1
            fl[N]=m
            for a,c in m.items(): facs[a]=max(facs.get(a,0),c)
        tot=[Fr(0)]
        w=Fr(1)
        for i,N in enumerate(idx):
            q=Pi1(terms,K,N+s)
            for a,c in facs.items():
                for _ in range(c-fl[N].get(a,0)): q=[(q[k]*a*a if k<len(q) else 0)+(q[k-1] if k else 0) for k in range(len(q)+1)]
            tot+=[Fr(0)]*(len(q)-len(tot))
            for k in range(len(q)): tot[k]+=w*q[k]
            w*=Fr(2*i+1,2*i+2)
        assert R.positive(tot),n
        if n==1: assert facs[0]==1
    print("(i) n = 0,...,12: OK")
    n0=322
    assert all(R.positive(Pi1(terms,K,n+s)) for n in range(13,n0)); print("(ii) n = 13,...,%d: OK"%(n0-1))
    # (iii): Pi1 as a polynomial in X (z = z_{n0}+X) and T by interpolation in z at integer points (degree <= 13+margin)
    deg=2*(max(max(t[:2]) for t in terms)+K)
    rows=[Pi1(terms,K,n0+s+2*i) for i in range(deg+1)]; L=max(map(len,rows)); rows=[r+[Fr(0)]*(L-len(r)) for r in rows]
    dif=R.diff(rows)                                                  # f(X) = sum_k binom(X,k) dif[k]
    # binom(X,k) in powers of X
    P={}; b=[Fr(1)]
    for k in range(deg+1):
        for j,cj in enumerate(dif[k]):
            if cj!=0:
                for i,bi in enumerate(b):
                    if bi!=0: P[(i,j)]=P.get((i,j),0)+bi*cj*4**j       # y = 4T
        b=[((b[i-1] if i else 0)-(k*b[i] if i<len(b) else 0))/Fr(k+1) for i in range(len(b)+1)]
    P={k:v for k,v in P.items() if v!=0}
    m=1
    for v in P.values(): m=lcm(m,v.denominator)
    P={k:int(v*m) for k,v in P.items()}
    y0=Fr(n0-1,2)                                                     # y = z-8
    A={(1,0):9,(0,0):9*y0,(0,1):1}; B={(2,0):3,(1,0):6*y0,(0,0):3*y0*y0,(0,1):10}
    A={k:Fr(v)*4 for k,v in A.items()}; B={k:Fr(v)*4 for k,v in B.items()}
    A={k:int(v) for k,v in A.items()}; B={k:int(v) for k,v in B.items()}
    def mul(p,q):
        r={}
        for (a,b),v in p.items():
            for (e,f),w in q.items(): r[(a+e,b+f)]=r.get((a+e,b+f),0)+v*w
        return r
    k=0
    while not (all(v>=0 for v in P.values()) and P.get((0,0),0)>0):
        P=mul(mul(P,A),B); k+=1; assert k<=60
    print("(iii) n >= %d: OK with the exponent %d; %d coefficients"%(n0,k,len(P)))
    print("ORDER 14 CONFIRMED")
    print("%.0f s"%(time.time()-t0),file=sys.stderr)
if __name__=="__main__": main(sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'anc','certificates.json'))
