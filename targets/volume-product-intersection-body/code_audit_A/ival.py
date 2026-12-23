# Minimal interval arithmetic with outward rounding (math.nextafter after every operation); written for this audit.
import math
dn=lambda v: math.nextafter(v,-math.inf)
up=lambda v: math.nextafter(v,math.inf)
class I:
    __slots__=('lo','hi')
    def __init__(s,lo,hi=None):
        if hi is None:
            if isinstance(lo,int): assert abs(lo)<2**53; hi=float(lo); lo=float(lo)
            else: hi=lo
        s.lo=float(lo); s.hi=float(hi); assert s.lo<=s.hi
    def __add__(s,o): return I(dn(s.lo+o.lo),up(s.hi+o.hi))
    def __sub__(s,o): return I(dn(s.lo-o.hi),up(s.hi-o.lo))
    def __mul__(s,o):
        p=(s.lo*o.lo,s.lo*o.hi,s.hi*o.lo,s.hi*o.hi); return I(dn(min(p)),up(max(p)))
    def __truediv__(s,o):
        assert o.lo>0 or o.hi<0; p=(s.lo/o.lo,s.lo/o.hi,s.hi/o.lo,s.hi/o.hi); return I(dn(min(p)),up(max(p)))
    def sq(s):
        a,b=abs(s.lo),abs(s.hi); hi=max(a,b); lo=0.0 if s.lo<=0<=s.hi else min(a,b); return I(max(0.0,dn(lo*lo)),up(hi*hi))
def sqrt(x): assert x.lo>=0; return I(max(0.0,dn(math.sqrt(x.lo))),up(math.sqrt(x.hi)))
def log(x):  # libm log has error below 1 ulp; we allow 4 ulps
    lo,hi=math.log(x.lo),math.log(x.hi)
    for _ in range(4): lo,hi=dn(lo),up(hi)
    return I(lo,hi)
