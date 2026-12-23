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
class H:                # value, gradient and Hessian with respect to 3 variables (dictionaries; missing = 0)
    __slots__=('v','g','h')
    def __init__(s,v,g=None,h=None): s.v=v; s.g=g or {}; s.h=h or {}
    @staticmethod
    def _ad(a,b):
        d=dict(a)
        for k,x in b.items(): d[k]=d[k]+x if k in d else x
        return d
    def __add__(s,o):
        if not isinstance(o,H): return H(s.v+o,s.g,s.h)
        return H(s.v+o.v,H._ad(s.g,o.g),H._ad(s.h,o.h))
    __radd__=__add__
    def __neg__(s): return H(-s.v,{k:-x for k,x in s.g.items()},{k:-x for k,x in s.h.items()})
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def _sc(s,o): return H(s.v*o,{k:x*o for k,x in s.g.items()},{k:x*o for k,x in s.h.items()})
    def __mul__(s,o):
        if not isinstance(o,H): return s._sc(iv(o))
        g=H._ad({k:x*o.v for k,x in s.g.items()},{k:x*s.v for k,x in o.g.items()}); h=H._ad({k:x*o.v for k,x in s.h.items()},{k:x*s.v for k,x in o.h.items()})
        for i,a in s.g.items():
            for j,b in o.g.items():         # symmetric Hessian, keys (i,j) with i<=j
                t=a*b; k=(min(i,j),max(i,j)); t=t*2. if i==j else t; h[k]=h[k]+t if k in h else t
        return H(s.v*o.v,g,h)
    __rmul__=__mul__
    def _comp(s,f0,f1,f2):  # f(s)
        g={k:x*f1 for k,x in s.g.items()}; h={k:x*f1 for k,x in s.h.items()}; K=sorted(s.g)
        for a in range(len(K)):
            for b in range(a,len(K)):
                k=(K[a],K[b]); t=(s.g[K[a]].sq() if a==b else s.g[K[a]]*s.g[K[b]])*f2; h[k]=h[k]+t if k in h else t
        return H(f0,g,h)
    def sq(s): return s._comp(s.v.sq(),s.v*2.,iv(2.))
    def inv(s): r=s.v.inv(); return s._comp(r,-(r.sq()),(r.sq()*r)*2.)
    def powi(s,q): return s._comp(powi(s.v,q),(powi(s.v,q-1) if q!=1 else iv(1.))*float(q),(powi(s.v,q-2) if q!=2 else iv(1.))*float(q*(q-1)))
    def pos(s): return s    # used only where the argument is known to be >=0
