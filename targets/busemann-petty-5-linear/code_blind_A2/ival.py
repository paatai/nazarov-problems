# Curated by Paata Ivanisvili
# Vectorised interval arithmetic with outward rounding (IEEE double, one nextafter per operation), and first derivatives (mean value form).
import numpy as np
from fractions import Fraction as Fr
INF=np.inf
dn=lambda x:np.nextafter(x,-INF)
up=lambda x:np.nextafter(x,INF)
class I:
    __slots__=('lo','hi')
    def __init__(s,lo,hi=None): s.lo=np.asarray(lo,float); s.hi=s.lo if hi is None else np.asarray(hi,float)
    def __add__(s,o): o=iv(o); return I(dn(s.lo+o.lo),up(s.hi+o.hi))
    __radd__=__add__
    def __neg__(s): return I(-s.hi,-s.lo)
    def __sub__(s,o): o=iv(o); return I(dn(s.lo-o.hi),up(s.hi-o.lo))
    def __rsub__(s,o): return iv(o)-s
    def __mul__(s,o):
        o=iv(o); a,b,c,d=s.lo*o.lo,s.lo*o.hi,s.hi*o.lo,s.hi*o.hi
        return I(dn(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def inv(s): assert np.all(s.lo>0) or np.all(s.hi<0); return I(dn(1/s.hi),up(1/s.lo))
    def __truediv__(s,o): return s*iv(o).inv()
    def __rtruediv__(s,o): return iv(o)*s.inv()
    def sq(s): m=np.maximum(np.abs(s.lo),np.abs(s.hi)); l=np.where((s.lo<=0)&(s.hi>=0),0.,np.minimum(np.abs(s.lo),np.abs(s.hi))); return I(np.maximum(dn(l*l),0.),up(m*m))
    def pos(s): return I(np.maximum(s.lo,0.),np.maximum(s.hi,0.))
    def __getitem__(s,k): return I(s.lo[k],s.hi[k])
def iv(x):
    if isinstance(x,I): return x
    if isinstance(x,Fr):
        f=float(x); return I(f if Fr(f)<=x else dn(f),f if Fr(f)>=x else up(f))
    return I(x)
def powi(x,q):          # integer power of a positive interval (monotone)
    p=abs(q); r=None; b=x
    while p:
        if p&1: r=b if r is None else r*b
        p>>=1
        if p: b=b*b
    return r if q>0 else r.inv()
class A:                # value and derivatives with respect to the variables 0..3
    __slots__=('v','d')
    def __init__(s,v,d=None): s.v=v; s.d=d or {}
    def __add__(s,o):
        if not isinstance(o,A): return A(s.v+o,dict(s.d))
        d=dict(s.d)
        for k,x in o.d.items(): d[k]=d[k]+x if k in d else x
        return A(s.v+o.v,d)
    __radd__=__add__
    def __neg__(s): return A(-s.v,{k:-x for k,x in s.d.items()})
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,A): o=iv(o); return A(s.v*o,{k:x*o for k,x in s.d.items()})
        d={k:x*o.v for k,x in s.d.items()}
        for k,x in o.d.items(): t=x*s.v; d[k]=d[k]+t if k in d else t
        return A(s.v*o.v,d)
    __rmul__=__mul__
    def sq(s): t=s.v*2.; return A(s.v.sq(),{k:x*t for k,x in s.d.items()})
    def inv(s): r=s.v.inv(); t=-(r.sq()); return A(r,{k:x*t for k,x in s.d.items()})
    def powi(s,q): t=powi(s.v,q-1)*float(q) if q!=1 else iv(1.); return A(powi(s.v,q),{k:x*t for k,x in s.d.items()})
    def pos(s):         # max(.,0); derivative in [0,1]*derivative
        a=(s.v.lo>=0)*1.; b=(s.v.hi>0)*1.; f=I(a,b); return A(s.v.pos(),{k:x*f for k,x in s.d.items()})
