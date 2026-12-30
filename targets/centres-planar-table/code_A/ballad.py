# Curated by Paata Ivanisvili
"""Rigorous ball arithmetic with forward automatic differentiation (python-flint, 64 bits).
V(v,d): v = ball that contains the values of a function on a box, d = list of balls that contain its partial derivatives.
bnb(): branch and bound; a box is accepted if a list of tests, evaluated with the intersection of the natural
extension and the mean value form f(c)+sum f_i(box)(x_i-c_i), gives a certain inequality."""
from flint import arb, ctx
ctx.prec = 64
PI = arb.pi()
class V:
    __slots__ = ("v", "d")
    def __init__(s, v, d): s.v = v; s.d = d
    def __add__(s, o):
        if isinstance(o, V): return V(s.v+o.v, [x+y for x, y in zip(s.d, o.d)])
        return V(s.v+o, s.d)
    __radd__ = __add__
    def __neg__(s): return V(-s.v, [-x for x in s.d])
    def __sub__(s, o):
        if isinstance(o, V): return V(s.v-o.v, [x-y for x, y in zip(s.d, o.d)])
        return V(s.v-o, s.d)
    def __rsub__(s, o): return V(o-s.v, [-x for x in s.d])
    def __mul__(s, o):
        if isinstance(o, V):
            a, b = s.v, o.v
            return V(a*b, [a*y+b*x for x, y in zip(s.d, o.d)])
        return V(s.v*o, [x*o for x in s.d])
    __rmul__ = __mul__
    def __truediv__(s, o):
        if isinstance(o, V):
            q = s.v/o.v
            return V(q, [(x-q*y)/o.v for x, y in zip(s.d, o.d)])
        return V(s.v/o, [x/o for x in s.d])
    def __rtruediv__(s, o):
        q = o/s.v
        return V(q, [-q*x/s.v for x in s.d])
def _f(x, f, df):
    if isinstance(x, V):
        g = df(x.v)
        return V(f(x.v), [g*t for t in x.d])
    return f(x)
def sin(x): return _f(x, lambda a: a.sin(), lambda a: a.cos())
def cos(x): return _f(x, lambda a: a.cos(), lambda a: -a.sin())
def log(x): return _f(x, lambda a: a.log(), lambda a: 1/a)
def atan(x): return _f(x, lambda a: a.atan(), lambda a: 1/(1+a*a))
def sqrt(x): return _f(x, lambda a: a.sqrt(), lambda a: 1/(2*a.sqrt()))
def _sq(a):
    if not a.contains(0): return a*a
    u = arb(abs(a).upper())
    return (u*u).union(arb(0))
def sq(x):
    if isinstance(x, V): return V(_sq(x.v), [2*x.v*t for t in x.d])
    return _sq(x)
def ball(lo, hi):
    """ball that contains the interval [lo,hi] (lo, hi floats or balls)"""
    return arb(lo).union(arb(hi))
def var(b, i, n):
    d = [arb(0)]*n; d[i] = arb(1)
    return V(b, d)
def enclose(fun, balls, centres):
    """fun: list of n numbers -> dict name -> number. Returns dict name -> ball, and dict name -> gradient."""
    n = len(balls)
    X = [var(b, i, n) for i, b in enumerate(balls)]
    F = fun(X); C = fun(centres)
    enc = {}; grad = {}
    for k, f in F.items():
        e = C[k]
        for g, b, c in zip(f.d, balls, centres): e = e+g*(b-c)
        nat = f.v
        if not e.is_finite(): enc[k] = nat
        elif not nat.is_finite(): enc[k] = e
        else: enc[k] = (e, nat)
        grad[k] = f.d
    return enc, grad
def _balls(x): return x if isinstance(x, tuple) else (x,)
def neg(enc, k): return any(bool(e < 0) for e in _balls(enc[k]))
def pos(enc, k): return any(bool(e > 0) for e in _balls(enc[k]))
def bnb(box, test, minwidth=1e-6, maxit=10**7):
    """test(box) -> (reason or None, index of the side to be bisected). Returns (#boxes, reasons, list of failed boxes)"""
    st = [box]; cnt = {}; n = 0; bad = []
    while st:
        b = st.pop(); n += 1
        r, k = test(b)
        if r is not None: cnt[r] = cnt.get(r, 0)+1; continue
        if b[k][1]-b[k][0] < minwidth or n > maxit:
            bad.append(b)
            if len(bad) > 3: break
            continue
        lo, hi = b[k]; m = (lo+hi)/2
        b1 = list(b); b2 = list(b); b1[k] = (lo, m); b2[k] = (m, hi)
        st.append(b1); st.append(b2)
    return n, cnt, bad
def widest(enc_grad, box, scale=None):
    con = []
    for i, (lo, hi) in enumerate(box):
        g = enc_grad[i]
        con.append((float(abs(g).upper()) if g.is_finite() else 1e6)*(hi-lo))
    return con.index(max(con))
