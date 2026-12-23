"""Test of the bound (A2), |B| <= C M^{-s-1} mu^{1-s}, on degenerate triangles, in exact arithmetic (no use of (K2)).
Two sides have length about 1, the short side has length mu = 2^-m, the angle at one end of it has the cosine c.
For the seven forms B = VL and for the dual kernels Box^k B of order 60-s the numbers
  N(m) = max_c |B| mu^{s-1}   are printed for m = 4, 8, 16, 32;  (a) short side |y-z|,  (b) short side |x-y|.
They must stay bounded when m grows.  For comparison (c): the largest single monomial at m = 32 (size of the cancellation)."""
from lib6 import *
from aud4_quadrature import box
CS = [Fr(j, 8) for j in range(-8, 9)]
def value(B, p):
    lo = [min(m[i] for m in B) for i in range(3)]; hi = [max(m[i] for m in B) for i in range(3)]; pw = []
    for i in range(3):
        x = q(p[i]); a = {lo[i]: x**lo[i]}
        for n in range(lo[i]+1, hi[i]+1): a[n] = a[n-1]*x
        pw.append(a)
    t = [q(c)*pw[0][m[0]]*pw[1][m[1]]*pw[2][m[2]] for m, c in B.items()]
    return sum(t, fmpq(0)), max(abs(x) for x in t)
def row(B, s):
    out = []
    for kind in 'ab':
        for m in (4, 8, 16, 32):
            mu = Fr(1, 2**m); best = 0; big = 0
            for c in CS:
                far = 1+2*mu*c+mu*mu; p = (Fr(1), far, mu*mu) if kind == 'a' else (mu*mu, Fr(1), far)
                if min(p) <= 0: continue
                v, g = value(B, p); w = q(mu**(s-1)); best = max(best, abs(v)*w); big = max(big, g*w)
            out.append((float(best), float(big)))
    return out
for f in forms6():
    s = f['s']; H = (s+1)//2; B = V(L_dict(f['beta'], H)); todo = [(s, B)]
    if s < 30:
        for _ in range(30-s): B = box(B)
        todo.append((60-s, B))
    for t, G in todo:
        r = row(G, t); n = max(max(x for x, _ in r), 1e-300)
        print('order %d (%s): (a) %s ; (b) %s ; largest monomial / value at m=32: %.0e, %.0e' % (t, 'VL' if t == s else 'Box^%d VL' % (30-s),
              ' '.join('%.3g' % x for x, _ in r[:4]), ' '.join('%.3g' % x for x, _ in r[4:]), r[3][1]/r[3][0], r[7][1]/r[7][0]), flush=True)
