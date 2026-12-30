# Curated by Paata Ivanisvili
"""Rigorous check of U(eta min(u,1)) <= X q^2+Y(u-q)^2+2B q(u-q)+C q^4+F q^3+J q^2(u-q) for ALL real q,u, U(x)=-log(1-x)-x (SYSTEM.md (12.2)).
For fixed u subtract C(q^2+gq/(2C)+vu)^2, g=F-J; the rest is a quadratic form in (u,q) with matrix
 [[Y-Cv^2-r, -(h+gv/2)],[., j+(J-2Cv)u]], h=Y-B, j=X+Y-2B-g^2/(4C), r=sup U/u^2 on the cell; determinant affine in u for fixed v."""
import math
import numpy as np
from flint import arb, fmpq
from entry import up, lo
def Uarb(x): return -(1-x).log()-x
def fr(x, k=6): return fmpq(int(round(x*10**k)), 10**k)

def check(eta, co, U0=64, depth=14, stats=None):
    """eta fmpq, co=(X,Y,B,C,F,J) fmpq"""
    X, Y, B, C, F, J = co; e = arb(eta)
    if not (C > 0 and Y > 0): return False
    g = F-J; h = Y-B; j = X+Y-2*B-g*g/(4*C)
    if not j > 0: return False
    Xf, Yf, Bf, Cf, Ff, Jf = [int(c.p)/int(c.q) for c in co]; gf = Ff-Jf; hf = Yf-Bf; jf = Xf+Yf-2*Bf-gf*gf/(4*Cf)
    Ue = up(Uarb(e))
    def r_of(a, b):
        # sup of U(eta min(u,1))/u^2 on [a,b]
        if b <= 0:
            if b == 0: return up(e*e/2)
            x = arb(b); return up(Uarb(e*x)/x**2)
        if b <= 1: x = arb(b); return up(Uarb(e*x)/x**2)
        if a >= 1: return up(Ue/arb(a)**2)
        return Ue
    def test(a, b, r, v):
        a11 = arb(Y-C*v*v)-r
        if not bool(a11 > 0): return False
        off = arb((h+g*v/2)**2)
        for u in (a, b):
            a22 = j+(J-2*C*v)*u
            if not a22 > 0: return False
            if not bool(a11*arb(a22) > off): return False
        return True
    vmax = math.sqrt(Yf/Cf); base_ = np.linspace(-1, 1, 41)
    def bestv(a, b, rf):
        # maximise min over endpoints of a11*a22-off over v (float)
        c0, st = 0., vmax; best = (-1e9, 0.); af, bf = float(a), float(b)
        for rep in range(3):
            v = c0+st*base_; a11 = Yf-Cf*v*v-rf; x1 = jf+(Jf-2*Cf*v)*af; x2 = jf+(Jf-2*Cf*v)*bf
            w = np.where((a11 > 0) & (x1 > 0) & (x2 > 0), a11*np.minimum(x1, x2), -1.)-(hf+gf*v/2)**2
            i = int(w.argmax())
            if w[i] > best[0]: best = (float(w[i]), float(v[i]))
            c0 = best[1]; st /= 12
        return best
    # infinity
    v = J/(2*C)
    rinf = up(Uarb(-e*U0)/arb(U0)**2)
    if not (bool(arb(Y-C*v*v)-rinf > 0) and bool((arb(Y-C*v*v)-rinf)*arb(j) > arb((h+g*v/2)**2))): return False
    cnt = 0
    base = [fmpq(-U0), fmpq(-32), fmpq(-16), fmpq(-8), fmpq(-4), fmpq(-2), fmpq(-1), fmpq(-1, 2), fmpq(-1, 4), fmpq(0), fmpq(1, 8), fmpq(1, 4), fmpq(3, 8), fmpq(1, 2), fmpq(5, 8), fmpq(3, 4), fmpq(7, 8), fmpq(1), fmpq(9, 8), fmpq(5, 4), fmpq(3, 2), fmpq(2), fmpq(4), fmpq(8), fmpq(16), fmpq(32), fmpq(U0)]
    st = [(a, b, 0) for a, b in zip(base[:-1], base[1:])]
    while st:
        a, b, k = st.pop(); cnt += 1
        r = r_of(a, b); w, v = bestv(a, b, float(r))
        if w > 0 and test(a, b, r, fr(v, 7)): continue
        if k >= depth: return False
        c = (a+b)/2; st += [(a, c, k+1), (c, b, k+1)]
    if stats is not None: stats.append(cnt)
    return True
