"""Proposition 2 of constructor_A6.md: the seven forms in dimension 60 (only the numbers beta(u,v) are read)."""
import time
from lib6 import *
for f in forms6():
    t0 = time.time(); s, d, K, beta = f['s'], f['d'], f['K'], f['beta']; H = (s+1)//2
    L = L_dict(beta, H); B = V(L); cB = vertex_constant(B, H)
    assert cB == 2*(s-1) and max(u+v for u, v in beta) < d//2+1 and min(v for u, v in beta) >= -K
    k2 = structure_K2(L, H, K); assert k2
    Pm = calP(beta, H, K, d); ce = as_e(Pm)
    depth = 0; nonneg = 0
    for l in range(0, 60):
        x = q(Xl(l, d)); p = fmpq_poly([c(x) for c in ce]); r = positive(p, max(1, abs(Xl(l, d)))); assert r is not None, (s, l); depth = max(depth, r)
        nonneg += min(p[i] for i in range(p.degree()+1)) >= 0
    # l >= 60: the stated certificate, by substitution
    sh = Pm.compose(X+q(Xl(60, d)), e, ctx=c2)
    g = sh*(X+e+f['c'])**f['k']; cf = {tuple(map(int, m)): c for m, c in g.terms()}
    assert min(cf.values()) >= 0 and cf[(0, 0)] > 0
    smallest = next(l for l in range(1, 61) if min(Pm.compose(X+q(Xl(l, d)), e, ctx=c2).coeffs()) >= 0) if f['k'] == 0 else None
    print('s=%2d: %3d coefficients, max u+v=%d, c_B=%d, (K2) own W: %s; P: degree %d in e, %d in X; l=0..59 positive (depth %d, %d of 60 with all coefficients >= 0); l>=60: exponent %d, %d coefficients >= 0%s  [%.1f s]' % (
        s, len(beta), max(u+v for u, v in beta), cB, k2, len(ce)-1, max(c.degree() for c in ce), depth, nonneg, f['k'], len(cf), '' if smallest is None else ' (already from l=%d on)' % smallest, time.time()-t0), flush=True)
print('ALL SEVEN FORMS: P(X_l,e) > 0 for all integers l >= 0 and all e >= 0')
