# Curated by Paata Ivanisvili
"""RIGOROUS check of the computation in constructor_A_part2.md, Section 5.  Reads the file of certificates, verifies each one (verify0.py: exact rational identity, Cholesky in ball arithmetic) and checks for
every d in exact arithmetic: (1) the delta-intervals [a,b] cover [1/d,end]; (2) U^2 < 2(1+a)(eta L_d)^2 on every interval; (3) for delta >= end: end=1, or d>=5 and d/(d+2) <= 2(1+end)(eta L_d)^2;
(4) for the other dimensions d<80: d/(d+2) <= 2(1+1/d)(eta L_d)^2 (a check of the hand proof for d>=50).
L_d is a rational number with 6 decimals; that it is a lower bound for h*_d is checked with lower.py in exact arithmetic (d=4: ball arithmetic for c_4/2)."""
import sys,json,lzma,numpy as np
from fractions import Fraction as Fr
from collections import defaultdict
import verify0, lower
from flint import arb
W0=Fr(37,150)
def lowsq(m,d):
    N=d-m; k=(N+1)//2; return Fr(N*N,(N+1)**2)*lower.EX(m,k)/lower.EX(m,k-1)
def Ld(d):
    if d==4:   # c_4/2=h_{1,4}: admissible T(w)=min(al*w,sqrt(w(1-w)),al*(1-w)), al=sqrt((1-w0)/w0), w0=W0 (chord, arc, chord): concave, T^2<=w(1-w); w=(1-cos th)/2 on the arc
        w0=arb(W0.numerator)/W0.denominator; al=((1-w0)/w0).sqrt(); th=(1-2*w0).acos(); C=1-2*w0
        I4=2*al**4*w0**5/5+2*(C-2*C**3/3+C**5/5)/32; I3=al**3*w0**4/2+((arb.pi()-2*th)*3/8+(2*th).sin()/2-(4*th).sin()/16)/16
        assert arb(3)/4*I4/I3>arb(34482)/100000; return Fr(34482,100000),1
    L2,m=max((lowsq(m,d),m) for m in range(1,min(d,d//2+3))); L=Fr(int(1e6*float(L2)**.5)-1,10**6); assert L*L<L2; return L,m
def load(line):
    c=json.loads(line); fh=float.fromhex; bl=[]
    for b in c['blocks']:
        n=len(b['Q']); Q=np.zeros((n,n))
        for i in range(n):
            for j in range(i+1): Q[i,j]=Q[j,i]=fh(b['Q'][i][j])
        bl.append((b['role'],b['loc'],[(ty,tuple(e)) for ty,e in b['items']],Q))
    B=Fr(c['b']); return dict(d=c['d'],a=Fr(c['a']),b=B,delta=(B.numerator,B.denominator),M=fh(c['M']),blocks=bl,free=[(nm,{tuple(e):fh(v) for e,v in D}) for nm,D in c['free']])
def main4(fn,end):
    """d=4: |g-o|<0.34482 diam K for diam^2<=2(1+end)R^2 (Theorem 12)"""
    L,_=Ld(4); R=[]
    for line in lzma.open(fn,'rt'):
        c=load(line); assert c['d']==4; U,err,sh=verify0.verify(c); R.append((c['a'],c['b'],Fr(int(U.p),int(U.q)),err))
    R.sort(); ok=R[0][0]==Fr(1,4) and R[-1][1]>=end and all(x[1]==y[0] for x,y in zip(R,R[1:])) and all(U*U<2*(1+a)*L*L for a,b,U,e in R)
    for a,b,U,e in R: print("delta in [%s,%s]: |g-o|/diam <= %.6f, residual %.1e"%(a,b,float(U)/(2*(1+float(a)))**.5,e))
    print("d=4, diam^2 <= %s R^2: |g-o| < 0.34482 diam K :"%(2*(1+end)),"VERIFIED" if ok else "NOT VERIFIED")
def main(fn,eta,ds=None):
    rows=defaultdict(list)
    for line in lzma.open(fn,'rt'):
        c=load(line)
        if ds and c['d'] not in ds: continue
        U,err,sh=verify0.verify(c); rows[c['d']].append((c['a'],c['b'],Fr(int(U.p),int(U.q)),err))
    bad=0; worst=0
    for d in sorted(rows):
        L,m=Ld(d); B=eta*L; R=sorted(rows[d]); ok=R[0][0]==Fr(1,d)
        for (a,b,U,e),nx in zip(R,R[1:]+[None]):
            ok&= a<b and U*U<2*(1+a)*B*B and (nx is None or nx[0]==b)
        end=R[-1][1]; ok&= end==1 or (d>=5 and Fr(d,d+2)<=2*(1+end)*B*B); bad+=not ok
        q=max(float(U)/(2*(1+float(a)))**.5 for a,b,U,e in R); er=max(e for *_,e in R); worst=max(worst,er)
        print("d=%2d L_d=%.6f (m=%d) eta*L_d=%.6f cells %2d on [1/%d,%s] max U/diam %.6f max residual %.1e : %s"%(d,float(L),m,float(B),len(R),d,end,q,er,"VERIFIED" if ok else "NOT VERIFIED"),flush=True)
    if not ds:
        for d in range(5,80):    # dimensions without certificates: |g|^2<=d/(d+2), diam^2>=2(1+1/d) for all delta
            if d in rows: continue
            L,m=Ld(d); ok=Fr(d,d+2)<=2*(1+Fr(1,d))*(eta*L)**2; bad+=not ok
            if d<60 or not ok: print("d=%2d L_d=%.6f (m=%d) eta*L_d=%.6f no certificate needed: %s"%(d,float(L),m,float(eta*L),"VERIFIED" if ok else "NOT VERIFIED"),flush=True)
    print("dimensions",len(rows),"not verified",bad,"largest residual %.1e"%worst)
if __name__=="__main__" and sys.argv[2]=="small": main4(sys.argv[1],Fr(sys.argv[3]))
elif __name__=="__main__": main(sys.argv[1],Fr(sys.argv[2]),[int(x) for x in sys.argv[3:]] or None)
