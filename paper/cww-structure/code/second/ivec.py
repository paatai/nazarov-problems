# Curated by Paata Ivanisvili
"""Vectorised interval arithmetic in IEEE double precision.
Only +,-,*,/ and sqrt are used; these operations are correctly rounded, so that
one step of nextafter to the outside gives a rigorous enclosure."""
import numpy as np
INF=np.inf
def dn(x): return np.nextafter(x,-INF)
def up(x): return np.nextafter(x,INF)
class IV:
    __slots__=("lo","hi")
    def __init__(s,lo,hi=None):
        s.lo=np.asarray(lo,dtype=float); s.hi=s.lo if hi is None else np.asarray(hi,dtype=float)
    @staticmethod
    def c(o): return o if isinstance(o,IV) else IV(float(o))
    def __neg__(s): return IV(-s.hi,-s.lo)
    def __add__(s,o):
        o=IV.c(o); return IV(dn(s.lo+o.lo),up(s.hi+o.hi))
    __radd__=__add__
    def __sub__(s,o):
        o=IV.c(o); return IV(dn(s.lo-o.hi),up(s.hi-o.lo))
    def __rsub__(s,o): return IV.c(o)-s
    def __mul__(s,o):
        o=IV.c(o)
        a=s.lo*o.lo;b=s.lo*o.hi;c=s.hi*o.lo;d=s.hi*o.hi
        return IV(dn(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def inv(s):
        if np.any((s.lo<=0)&(s.hi>=0)): raise ZeroDivisionError
        return IV(dn(1.0/s.hi),up(1.0/s.lo))
    def __truediv__(s,o): return s*IV.c(o).inv()
    def __rtruediv__(s,o): return IV.c(o)*s.inv()
    def sq(s):
        a=s.lo*s.lo;b=s.hi*s.hi
        lo=np.where((s.lo<=0)&(s.hi>=0),0.0,np.maximum(dn(np.minimum(a,b)),0.0))
        return IV(lo,up(np.maximum(a,b)))
    def sqrt(s):
        return IV(np.maximum(dn(np.sqrt(np.maximum(s.lo,0.0))),0.0),up(np.sqrt(s.hi)))
    def meet(s,o): return IV(np.maximum(s.lo,o.lo),np.minimum(s.hi,o.hi))
S3=IV(dn(np.sqrt(3.0)),up(np.sqrt(3.0)))
