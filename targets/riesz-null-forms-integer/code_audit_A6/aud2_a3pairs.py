"""The pairs (49,65), (61,76) (used in the proof of Theorem 13) and (101,115) of constructor_A3.md, Table 4 (K = 0).
Only s, d and the numbers kappa_t are read; L = L_0 + sum kappa_t L_t is built here."""
import time, sys
from lib6 import *
for f in forms3():
    s, d, beta = f['s'], f['d'], f['beta']; H = (s+1)//2
    if s > (int(sys.argv[1]) if len(sys.argv) > 1 else 101): continue
    t0 = time.time(); L = L_dict(beta, H); cB = vertex_constant(V(L), H)
    assert cB == 2*(s-1) and all(v >= 0 and u+v <= H for u, v in beta) and sum(b for (u, v), b in beta.items() if v == 0) == 0
    ce = as_e(calP(beta, H, 0, d)); depth = 0
    # l < l1 by Bernstein subdivision; l >= l1: all coefficients of P(X_{l1}+X',e) >= 0
    def shifted(l):
        x = fmpq_poly([q(Xl(l, d)), 1]); return [c(x) for c in ce]
    l1 = next((l for l in range(2, 400) if all(min(c[i] for i in range(c.degree()+1)) >= 0 for c in shifted(l))), None)
    assert l1 is not None and shifted(l1)[0][0] > 0
    for l in range(0, l1):
        x = q(Xl(l, d)); r = positive(fmpq_poly([c(x) for c in ce]), max(1, abs(Xl(l, d)))); assert r is not None, (s, l); depth = max(depth, r)
    print('(%d,%d): %d coefficients, c_B=%d, v>=0, u+v<=H, sum beta(u,0)=0; P: degree %d in e, %d in X; l<%d positive (depth %d); l>=%d: all coefficients >= 0  [%.1f s]' % (
        s, d, len(beta), cB, len(ce)-1, max(c.degree() for c in ce), l1, depth, l1, time.time()-t0), flush=True)
