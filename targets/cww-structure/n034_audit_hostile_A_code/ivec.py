# Curated by Paata Ivanisvili
"""Vectorised interval arithmetic with outward rounding (numpy double precision, nextafter after every operation).
Independent of ball arithmetic libraries.  exp/log: library value widened by 4 ulp (glibc errors are below 1 ulp)."""
import numpy as np
INF=np.inf
def dn(x): return np.nextafter(x,-INF)
def up(x): return np.nextafter(x,INF)
class IV:
    __slots__=('l','h')
    def __init__(s,l,h=None):
        s.l=np.asarray(l,dtype=float); s.h=np.asarray(l if h is None else h,dtype=float)
    @staticmethod
    def of(x): return x if isinstance(x,IV) else IV(np.asarray(x,dtype=float))
    def __add__(s,o): o=IV.of(o); return IV(dn(s.l+o.l),up(s.h+o.h))
    __radd__=__add__
    def __neg__(s): return IV(-s.h,-s.l)
    def __sub__(s,o): o=IV.of(o); return IV(dn(s.l-o.h),up(s.h-o.l))
    def __rsub__(s,o): return IV.of(o)-s
    def __mul__(s,o):
        o=IV.of(o)
        a=s.l*o.l; b=s.l*o.h; c=s.h*o.l; d=s.h*o.h
        return IV(dn(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def inv(s):
        bad=(s.l<=0)&(s.h>=0)
        with np.errstate(divide='ignore',invalid='ignore'):
            l=np.where(bad,-INF,dn(1/s.h)); h=np.where(bad,INF,up(1/s.l))
        return IV(l,h)
    def __truediv__(s,o): return s*IV.of(o).inv()
    def __rtruediv__(s,o): return IV.of(o)*s.inv()
    def sq(s):
        a=s.l*s.l; b=s.h*s.h; z=(s.l<=0)&(s.h>=0)
        return IV(np.where(z,0.0,np.maximum(dn(np.minimum(a,b)),0.0)),up(np.maximum(a,b)))
    def cube(s): return IV(dn(dn(s.l*s.l)*s.l) if False else dn(dn(s.l*s.l*s.l)),up(up(s.h*s.h*s.h)))
    def sqrt(s): return IV(np.maximum(dn(np.sqrt(np.maximum(s.l,0))),0),up(np.sqrt(s.h)))
    def exp(s):
        l=np.exp(s.l); h=np.exp(s.h)
        for _ in range(4): l=dn(l); h=up(h)
        return IV(np.maximum(l,0),h)
    def log(s):
        l=np.log(s.l); h=np.log(s.h)
        for _ in range(4): l=dn(l); h=up(h)
        return IV(l,h)
    def abs(s):
        z=(s.l<=0)&(s.h>=0); a=np.abs(s.l); b=np.abs(s.h)
        return IV(np.where(z,0,np.minimum(a,b)),np.maximum(a,b))
    def meet(s,o): return IV(np.maximum(s.l,o.l),np.minimum(s.h,o.h))
    def hull(s,o): return IV(np.minimum(s.l,o.l),np.maximum(s.h,o.h))
    def __getitem__(s,i): return IV(s.l[i],s.h[i])
S3=IV(dn(np.sqrt(3.0)),up(np.sqrt(3.0)))
TMAX=S3-1
