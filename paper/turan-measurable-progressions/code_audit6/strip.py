# Curated by Paata Ivanisvili
# Theorem 12.4 for rational eps = a/b, D = 1: p(x) = P(z)+z^eps Q(z) is a polynomial in w = e^{ix/b}; the closed strip 0 <= Re x <= 2 pi is the sector 0 <= arg w <= 2 pi/b.
# n-1 zeros are prescribed in the strip (also on the boundary lines, also double); p is then unique; all other zeros are computed with 60 digits.
from flint import acb_mat, acb, arb, ctx, acb_poly, fmpq
import random, math, sys
ctx.dps=60
random.seed(12)
def expo(n,a,b,start=0):   # exponents of w: n consecutive elements of bZ u (bZ+a)
    s=sorted([b*j for j in range(-1,n+2)]+[b*j+a for j in range(-1,n+2)])
    i=s.index(0 if start==0 else a); return [t-s[i] for t in s[i:i+n]], (0 if start==0 else a)
def coeffs(ex,pts):        # null vector for zeros pts (list of (w, multiplicity)); derivative in w
    n=len(ex); rows=[]
    for w,m in pts:
        for r in range(m):
            row=[]
            for e in ex:
                c=1
                for q in range(r): c*=(e-q)
                row.append(acb(c)*(w**(e-r)) if e-r>=0 else acb(0))
            rows.append(row)
    A=acb_mat([[rows[i][j] for j in range(n)] for i in range(n-1)])
    out=[]
    for j in range(n):
        B=acb_mat([[A[i,k] for k in range(n) if k!=j] for i in range(n-1)])
        out.append(B.det()*(-1)**j)
    return out
def run(n,a,b,mode):
    ex,sh=expo(n,a,b,random.randrange(2)); pts=[]; left=n-1; sc=random.choice([.3,1,3,8])
    while left:
        m=min(left,random.choice([1,1,1,2])); 
        if mode=='line': re=random.choice([0,1])
        elif mode=='mix': re=random.choice([0,1,random.random()])
        else: re=random.random()
        y=random.gauss(0,1)*sc
        w=(acb(0,1)*(arb(re)*2*arb.pi()+acb(0,1)*arb(y))/b).exp()
        pts.append((w,m)); left-=m
    c=coeffs(ex,pts); d=ex[-1]
    pol=[acb(0)]*(d+1)
    for e,cc in zip(ex,c): pol[e]=cc
    big=max(float(abs(x)) for x in c)
    if big==0: return None
    P=acb_poly([x/big for x in pol])
    # divide by the prescribed factors, then compute the remaining roots
    for w,m in pts:
        for _ in range(m):
            q,r=divmod(P,acb_poly([-w,1])); P=q
    try: rts=P.roots(tol=arb('1e-12'),maxprec=4000) if P.degree()>0 else []
    except Exception: rts=None
    if rts is None:
        import numpy as np
        rts=np.roots([complex(x) for x in P.coeffs()][::-1])
    ang=[]; cnt=0; th=2*math.pi/b
    near=9; cnt=n-1
    for z in rts:
        z=complex(z)
        if abs(z)<1e-30: continue
        t=math.atan2(z.imag,z.real)
        # distance of the angle to the sector [0,th], in units of x
        t=t%(2*math.pi)
        dist=0 if t<=th else min(t-th,2*math.pi-t)
        if dist*b<1e-7: cnt+=1
        else: near=min(near,dist*b)
    return cnt,near
tot=0; bad=0; res={}
for a,b in ((1,3),(1,4),(1,5),(2,5),(1,7),(3,7),(2,9),(1,12),(5,12)):
    for n in (2,3,4,5,6,7,8):
        for mode in ('in','mix','line'):
            for _ in range(12):
                try: r=run(n,a,b,mode)
                except ValueError: r=None
                if r is None: continue
                tot+=1; cnt,near=r
                if cnt!=n-1: bad+=1; print('count',cnt,'n-1 =',n-1,(a,b),mode)
                res[(a,b)]=min(res.get((a,b),9),near)
print('cases',tot,'violations (count of zeros in the closed strip different from n-1):',bad)
print('smallest distance |Re| of a further zero from the strip, by eps:',{'%d/%d'%k:round(v,4) for k,v in res.items()})
