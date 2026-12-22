# Curated by Paata Ivanisvili
# Independent check of the inequalities (6.4), (6.5) of constructor_A2.md (d >= 1000), written from the text only.
# Exact rational arithmetic (fractions) with outward rounding to 60 binary digits; exp by its Taylor series with remainder, sqrt by integer square roots.
from fractions import Fraction as Q
from math import isqrt
SC=1<<60
def dn(x): return Q((x.numerator*SC)//x.denominator,SC)
def up(x): return Q(-((-x.numerator*SC)//x.denominator),SC)
class I:
    __slots__=("lo","hi")
    def __init__(s,a,b=None): s.lo=dn(Q(a)); s.hi=up(Q(a if b is None else b))
    def __add__(a,b): b=I_(b); return I(a.lo+b.lo,a.hi+b.hi)
    __radd__=__add__
    def __neg__(a): return I(-a.hi,-a.lo)
    def __sub__(a,b): return a+(-I_(b))
    def __rsub__(a,b): return I_(b)+(-a)
    def __mul__(a,b):
        b=I_(b); p=(a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi); return I(min(p),max(p))
    __rmul__=__mul__
    def inv(a): assert a.lo>0; return I(1/a.hi,1/a.lo)
    def __truediv__(a,b): return a*I_(b).inv()
    def __rtruediv__(a,b): return I_(b)*a.inv()
def I_(x): return x if isinstance(x,I) else I(x)
def rt(a):
    def f(x,u):
        n=x.numerator*SC*SC//x.denominator; r=isqrt(n); return Q(r+(1 if u else 0),SC)
    return I(f(max(a.lo,Q(0)),0),f(max(a.hi,Q(0)),1))
def ex1(x):   # enclosure of exp(x), rational x, |x|<=3: exp(x/8)^8, 16 Taylor terms, |remainder| <= 2 |y|^16/16!
    y=x/8; t=Q(1); s=Q(1)
    for k in range(1,16): t=t*y/k; s+=t
    r=2*abs(y)**16/20922789888000; e=I(s-r,s+r)
    for _ in range(3): e=e*e
    return e
def ex(a): return I(ex1(a.lo).lo,ex1(a.hi).hi)
one=I(1); KA=I(Q(9987,10000),Q(10057,10000)); T=I(1-Q(21,100000),1+Q(21,100000)); c=lambda s:Q(s)
def F(sg,K):          # (6.4) on a box sigma in sg, K in K; kappa, t_1, t_2 run over their whole ranges
    x1=rt(one+sg)*T; x2=rt(one-sg)*T; w=c("1.5")*K*KA*sg
    return -c("3.006")*KA/(x1+x2)*ex(-w*x2)+c("0.4985")*(one-c("0.1051")*sg)*(x1+2)/((one+x1)*(one+x1))*ex(-w*x1)+c("0.9992")*(one+x2/2)/((one+x2)*(one+x2))*ex(w*x2)+c("1.498")*K*KA*KA*x2*x2*x2
def F1(sg):           # one-variable form: the term with exp(-w x_1) is dropped; then the rest increases with K, so K=0.895; kappa largest in front of the first term, smallest elsewhere
    x1=rt(one+sg)*T; x2=rt(one-sg)*T; w=I(c("1.5")*c("0.895")*c("0.9987"))*sg
    return -c("3.006")*c("1.0057")/(x1+x2)*ex(-w*x2)+c("0.9992")*(one+x2/2)/((one+x2)*(one+x2))*ex(w*x2)+c("1.498")*c("0.895")*c("0.9987")*c("0.9987")*x2*x2*x2
def H(sg):            # (6.5): right side minus left side, kappa over its whole range, K=1.0002
    x1=rt(one+sg)*T; x2=rt(I(max(1-sg.hi,Q(0)),1-sg.lo))*T; w=c("1.5")*c("1.0002")*KA*sg
    ch=(ex(w*x2)+ex(-w*x2))/2
    return c("0.9873")*(one-c("0.105")*(one+sg))*ex(-w*x1)-c("1.0002")*x2*x2*x2*ch
def mono(a,b):        # lower bound of F1 on [a,b] from monotone quantities taken at the unfavourable end (the table in the report)
    x2a=rt(I(1-a)); x2b=rt(I(1-b)); S=(rt(I(1+b))+x2b)*(1-Q(21,100000)); u=I(1+Q(21,100000)); l=I(1-Q(21,100000))
    ya=c("1.34075")*a*x2a*l; yb=c("1.34075")*b*x2b*l; y=min(dn(ya.lo),dn(yb.lo)); y=I(y,y)
    x=x2a*u
    return y.lo, (-c("3.0232")/S*ex(-y)+c("0.9992")*(one+x/2)/((one+x)*(one+x))*ex(y)+c("1.337")*x2b*x2b*x2b*l*l*l).lo
if __name__=="__main__":
    def rec1(f,a,b,dep=0):
        v=f(I(a,b))
        if v.lo>0: return v.lo,1
        assert dep<20,"not verified"; m=(a+b)/2; p,q=rec1(f,a,m,dep+1),rec1(f,m,b,dep+1); return min(p[0],q[0]),p[1]+q[1]
    N,M=150,10; best=None
    for i in range(N):
        for j in range(M):
            v=F(I(Q(3*i,4*N),Q(3*(i+1),4*N)),I(c("0.895")+(c("1.0002")-c("0.895"))*j/M,c("0.895")+(c("1.0002")-c("0.895"))*(j+1)/M)).lo
            assert v>0; best=v if best is None else min(best,v)
    print("(6.4): F > %.4f on [0,3/4] x [0.895,1.0002], %d boxes"%(float(best),N*M))
    r=[rec1(F1,Q(3*i,400),Q(3*(i+1),400)) for i in range(100)]; print("one-variable form F1 > %.4f on [0,3/4], %d intervals"%(float(min(x[0] for x in r)),sum(x[1] for x in r)))
    r=[rec1(H,Q(3,4)+Q(i,400),Q(3,4)+Q(i+1,400)) for i in range(100)]; print("(6.5): right side - left side > %.4f on [3/4,1], %d intervals"%(float(min(x[0] for x in r)),sum(x[1] for x in r)))
    # constants used in Section 6
    assert Q(2,3)*rt(I(c("0.105")*c("0.105")*c("0.105"))).lo*rt(I(2-c("0.105")/1000)).lo*999/rt(I(1000)).hi>1
    q=c("0.105")/1000; assert c("1.0016")*c("1.5")*c("2.0004")<c("3.006") and c("0.9977")/2*(1-2*q)**3>c("0.4985") and c("0.9998")*(1-q)**5>c("0.9992") and Q(3,2)*Q(997,998)>c("1.498")
    assert Q(998,999)*(1-q)**2>c("0.9987") and 1/rt(I(1-c("0.105")**2)).lo<c("1.0057") and rt(I(1-c("0.105")**2)).lo>c("0.99447")
    assert 2*(1-q)**3/((1-q/2)*((1-q)**2-q*q)**2)<c("2.0004") and (1/(1-q)**2-1)<c("2.101")/10**4 and 1/(1-c("0.9")*c("2.101")/10**4)<c("1.0002")
    assert ex1(-(c("0.582")**2)/(2*998)).lo>c("0.9998") and ex1(-c("2.25")/998).lo>c("0.9977") and ex1(-(c("2.135")/998+c("2.135")**2*999/Q(998)**2)).lo>c("0.9932")
    assert c("0.99447")*c("0.9997")*c("0.9932")>c("0.9873") and (c("1.5")*c("1.0002")*c("1.0057"))**2*2*(1+c("0.00021"))**2<c("2.135")**2 and (c("1.5")*c("1.0002")*c("1.0057")*c("0.75"))**2*c("1.75")*(1+c("0.00021"))**2<c("2.25")
    print("constants of Section 6: ok")
    pts=[Q(x) for x in ("0","0.1","0.2","0.3","0.4","0.47","0.53","0.58","0.62","0.65","0.68","0.7","0.72","0.74","0.75")]
    print("table: lower bounds of F1 by monotone quantities")
    for a,b in zip(pts,pts[1:]):
        y,v=mono(a,b); print("   [%.2f,%.2f]  y >= %.4f   F1 >= %.4f"%(float(a),float(b),float(y),float(v)))
