# Curated by Paata Ivanisvili
# The four scalar lines of LEMMA_29_30.md, own proof with integer interval arithmetic only (no library for balls or logarithms).
# Claim for all x>0, t=x-1:  Phi = al(t-log x)+be+ga t-t^2+sum b[2H^2-2(H-kt)^2/(1+ct)-F/x] > 0,  w piecewise linear, H=int_1^x w/u du, F=int_0^x w^2.
import json, sys
from fractions import Fraction as Q
P=110; ONE=1<<P
class I:                      # interval [a,b]/2^P, outward rounding
    __slots__=('a','b')
    def __init__(s,a,b): s.a=a; s.b=b
    def __add__(s,o): return I(s.a+o.a,s.b+o.b)
    def __sub__(s,o): return I(s.a-o.b,s.b-o.a)
    def __neg__(s): return I(-s.b,-s.a)
    def __mul__(s,o):
        p=(s.a*o.a,s.a*o.b,s.b*o.a,s.b*o.b); return I(min(p)>>P,-((-max(p))>>P))
    def sq(s):
        if s.a>=0: lo,hi=s.a*s.a,s.b*s.b
        elif s.b<=0: lo,hi=s.b*s.b,s.a*s.a
        else: lo,hi=0,max(s.a*s.a,s.b*s.b)
        return I(lo>>P,-((-hi)>>P))
    def inv(s):
        assert s.a>0; return I((ONE*ONE)//s.b,-((-ONE*ONE)//s.a))
def q(x): x=Q(x); return I((x.numerator<<P)//x.denominator,-((-(x.numerator<<P))//x.denominator))
def hull(x,y): return I(x.a,y.b)
def atanh2(z):                # 2 atanh(z) for rational 0<=z<=1/3, enclosure as interval
    z=q(z); z2=z.sq(); term=z; s=I(0,0); k=0
    while term.b>0 and k<200:
        s=I(s.a+term.a//(2*k+1),s.b-((-term.b)//(2*k+1))); term=term*z2; k+=1
    r=term.b*2+2; return I(2*s.a,2*(s.b+r))     # tail <= term/(1-z^2) <= 9/8 term
LN2=atanh2(Q(1,3))
def ln(x):                    # rational x>0
    x=Q(x); k=0
    while x>=Q(4,3): x/=2; k+=1
    while x<Q(2,3): x*=2; k-=1
    v=atanh2((x-1)/(x+1)) if x>=1 else -atanh2((1-x)/(1+x))
    kl=I(k*LN2.a,k*LN2.b) if k>=0 else I(k*LN2.b,k*LN2.a); return v+kl
def dec(s): return Q(s if isinstance(s,str) else repr(s))
class W:
    def __init__(s,z):
        s.x=[dec(v) for v in z['x']]; s.m=[dec(v) for v in z['m']]; s.k,s.c,s.b=dec(z['k']),dec(z['c']),dec(z['b']); n=len(s.m)
        assert s.x[0]==0 and len(s.x)==n+1 and all(u<v for u,v in zip(s.x,s.x[1:])) and min(s.m)>=0 and s.b>=0 and 0<=s.c<1
        w=Q(0); s.a=[]; s.F=[Q(0)]                                   # w = a+m x on piece i (last piece prolonged)
        for i in range(n):
            a=w-s.m[i]*s.x[i]; s.a.append(a); s.F.append(s.F[-1]+s.pr(i,s.x[i+1])-s.pr(i,s.x[i])); w=a+s.m[i]*s.x[i+1]
        assert s.a[0]==0
        # H on piece i = K_i + m x + a log x ; K_i from continuity and H(1)=0
        prim=lambda i,y: q(s.m[i]*y)+(q(s.a[i])*ln(y) if s.a[i]!=0 else I(0,0))
        K=[I(0,0)]
        for i in range(1,n): K.append(K[-1]+prim(i-1,s.x[i])-prim(i,s.x[i]))
        j=max(i for i in range(n) if s.x[i]<=1); h=K[j]+prim(j,Q(1)); s.K=[u-h for u in K]
        s.kq,s.cq,s.bq=q(s.k),q(s.c),q(s.b)
    def pr(s,i,y): a,m=s.a[i],s.m[i]; return a*a*y+a*m*y*y+m*m*y**3/3
    def piece(s,y): return max(i for i in range(len(s.m)) if s.x[i]<=y)
two=q(2); one=q(1)
def line(L):
    al,be,ga=dec(L['alpha']),dec(L['beta']),dec(L['gamma']); T=[W(z) for z in L['tests']]; assert al>=0
    Al,Be,Ga=q(al),q(be),q(ga)
    x0,x1=Q(1,1000),Q(2000); assert all(w.x[1]>x0 for w in T)
    # (i) 0<x<=x0: -log x >= -log x0
    X=hull(q(0),q(x0)); t=X-one; g=Al*(t-ln(x0))+Be+Ga*t-t.sq()
    for w in T: H=w.K[0]+q(w.m[0])*X; g=g+w.bq*(two*H.sq()-two*(H-w.kq*t).sq()*(one+w.cq*t).inv()-q(w.m[0]**2/3)*X.sq())
    assert g.a>0,'near 0'; m0=g.a/ONE
    # (ii) x>=x1: Phi/x^2, y=1/x, l=log(x)/x in [0,log(x1)/x1]; al(t-log x)>=0 is dropped
    y=hull(q(0),q(1/x1)); l=I(0,(ln(x1)*q(1/x1)).b); u=one-y; g=Be*y.sq()+Ga*u*y-u.sq()
    for w in T:
        i=len(w.m)-1; a,m=q(w.a[i]),q(w.m[i]); h=w.K[i]*y+m+a*l; r=h-w.kq*u
        d=one if w.c==0 else I(0,(q(1/x1)*(q(1/x1)+w.cq*(one-q(1/x1))).inv()).b)      # 1/(1+ct)=y/(y+c(1-y)) increases in y
        g=g+w.bq*(two*h.sq()-two*r.sq()*d-(q(w.m[i]**2/3)+q(w.a[i]*w.m[i])*y+q(w.a[i]**2)*y.sq()+q(w.F[i]-w.pr(i,w.x[i]))*y.sq()*y))
    assert g.a>0,'near infinity'; m1=g.a/ONE
    # (iii) between, piece by piece, mean value form
    N=sorted({x0,Q(1),x1}|{v for w in T for v in w.x[:-1] if v>x0}); cnt=0; best=(9e9,None)
    for p,r_ in zip(N,N[1:]):
        dat=[]
        for w in T: i=w.piece((p+r_)/2); dat.append((q(w.a[i]),q(w.m[i]),w.K[i],q(w.F[i]-w.pr(i,w.x[i])),q(w.a[i]**2),q(w.a[i]*w.m[i]),q(w.m[i]**2/3),w.kq,w.cq,w.bq))
        def ev(X,lX,iX,der):
            t=X-one; g=Al*(t-lX)+Be+Ga*t-t.sq(); d=Al*(one-iX)+Ga-two*t if der else None
            for a,m,K,F0,a2,am,m3,k,c,b in dat:
                H=K+m*X+a*lX; r=H-k*t; iq=(one+c*t).inv(); Fx=F0*iX+a2+am*X+m3*X.sq()
                g=g+b*(two*H.sq()-two*r.sq()*iq-Fx)
                if der:
                    wx=m+a*iX; d=d+b*(two*two*H*wx-two*two*r*(wx-k)*iq+two*c*r.sq()*iq.sq()-wx.sq()*X+Fx*iX)     # (F/x)'=w^2/x-F/x^2, w^2/x=wx^2 x
            return g,d
        st=[(p,r_)]
        while st:
            a_,b_=st.pop(); cnt+=1; mid=(a_+b_)/2; mid=Q(round(mid*2**60),2**60) if (b_-a_)>Q(1,2**40) else mid
            rad=max(b_-mid,mid-a_); X=hull(q(a_),q(b_)); _,d=ev(X,hull(ln(a_),ln(b_)),I(q(1/b_).a,q(1/a_).b),True); xm=q(mid); g,_=ev(xm,ln(mid),q(1/mid),False)
            if g.a/ONE<best[0]: best=(g.a/ONE,float(mid))
            D=max(abs(d.a),abs(d.b)); R=q(rad).b
            if g.a-((D*R)>>P)-1>0: continue
            if b_-a_<Q(1,10**9): return None
            st+=[(a_,mid),(mid,b_)]
    return cnt,m0,m1,best
if __name__=='__main__':
    f=sys.argv[1]
    for L in json.load(open(f))['lines']:
        r=line(L); print('alpha=%s beta=%s: %s'%(L['alpha'],L['beta'],'FAILED' if r is None else 'PROVED, %d intervals; margins: near 0 %.3g, near infinity %.3g, smallest value at midpoints %.3g at x=%.4f'%(r[0],r[1],r[2],*r[3])),flush=True)
