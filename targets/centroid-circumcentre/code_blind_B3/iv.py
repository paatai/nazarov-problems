"""Curated by Paata Ivanisvili
Vectorised interval arithmetic with outward rounding (IEEE double, numpy) and first order jets for the mean value form.
IV: arrays lo <= hi. Every elementary operation is computed in round-to-nearest and then moved outwards by one unit in the last place (np.nextafter).
Jet over a box {|x1-c1| <= r1, |x2-c2| <= r2}: v = enclosure of the values on the box, c = enclosure of the value at the centre, g1, g2 = enclosures of the partial derivatives on the box.
enc(): v intersected with c + g1 [-r1,r1] + g2 [-r2,r2].
"""
import numpy as np
INF = np.inf
dn = lambda a: np.nextafter(a, -INF)
up = lambda a: np.nextafter(a, INF)
class IV:
    __array_priority__ = 100
    def __init__(s, lo, hi=None): s.lo = np.asarray(lo, float); s.hi = s.lo if hi is None else np.asarray(hi, float)
    def __add__(s, o):
        if isinstance(o, Jet): return NotImplemented
        o = iv(o); return IV(dn(s.lo+o.lo), up(s.hi+o.hi))
    __radd__ = __add__
    def __neg__(s): return IV(-s.hi, -s.lo)
    def __sub__(s, o):
        if isinstance(o, Jet): return NotImplemented
        o = iv(o); return IV(dn(s.lo-o.hi), up(s.hi-o.lo))
    def __rsub__(s, o): return iv(o)-s
    def __mul__(s, o):
        if isinstance(o, Jet): return NotImplemented
        o = iv(o); a, b, c, d = s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi
        return IV(dn(np.minimum(np.minimum(a, b), np.minimum(c, d))), up(np.maximum(np.maximum(a, b), np.maximum(c, d))))
    __rmul__ = __mul__
    def sq(s):
        a, b = s.lo*s.lo, s.hi*s.hi; m = np.where((s.lo <= 0) & (s.hi >= 0), 0., np.minimum(a, b)); return IV(np.maximum(dn(m), 0), up(np.maximum(a, b)))
    def inv(s):
        assert np.all((s.lo > 0) | (s.hi < 0)); return IV(dn(1/s.hi), up(1/s.lo))
    def __truediv__(s, o): return s*iv(o).inv()
    def __rtruediv__(s, o): return iv(o)*s.inv()
    def cap(s, o): return IV(np.maximum(s.lo, o.lo), np.minimum(s.hi, o.hi))
def iv(x): return x if isinstance(x, IV) else IV(x)
class Jet:
    __array_priority__ = 200
    def __init__(s, v, c, g1, g2): s.v, s.c, s.g1, s.g2 = v, c, g1, g2
    def __add__(s, o): o = jet(o); return Jet(s.v+o.v, s.c+o.c, s.g1+o.g1, s.g2+o.g2)
    __radd__ = __add__
    def __neg__(s): return Jet(-s.v, -s.c, -s.g1, -s.g2)
    def __sub__(s, o): return s+(-jet(o))
    def __rsub__(s, o): return jet(o)+(-s)
    def __mul__(s, o):
        if not isinstance(o, Jet): o = iv(o); return Jet(s.v*o, s.c*o, s.g1*o, s.g2*o)
        return Jet(s.v*o.v, s.c*o.c, s.g1*o.v+s.v*o.g1, s.g2*o.v+s.v*o.g2)
    __rmul__ = __mul__
    def inv(s): w = s.v.inv(); m = -(w.sq()); return Jet(w, s.c.inv(), s.g1*m, s.g2*m)
    def __truediv__(s, o): return s*(o.inv() if isinstance(o, Jet) else iv(o).inv())
    def enc(s, r1, r2):
        e = s.c+s.g1*IV(-r1, r1)+s.g2*IV(-r2, r2); return s.v.cap(e)
def jet(x): return x if isinstance(x, Jet) else Jet(iv(x), iv(x), iv(0.), iv(0.))
def variables(c1, r1, c2, r2):
    o, z = iv(np.ones_like(c1)), iv(np.zeros_like(c1)); return Jet(IV(dn(c1-r1), up(c1+r1)), iv(c1), o, z), Jet(IV(dn(c2-r2), up(c2+r2)), iv(c2), z, o)
def horner(co, x):
    s = co[-1]
    for a in co[-2::-1]: s = s*x+a
    return s
