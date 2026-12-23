"""For the record (written after the report was final): crossed checks of the certificates.
(1) The pairs (49,65), (61,76) of constructor_A3.md with the program of the second reader (code_blind_A6/verify60.py).
    Only the dimension is changed (d/2 is a rational number, because 65 is odd); the kappa_t are turned into beta(u,v), K = 0.
(2) The seven certificates of the second reader (code_blind_A6/cert_s.json, dimension 60) with lib6.py:
    vertex sum, (K2) with own W_k, positivity of the polynomial for l < l1 by subdivision and for l >= l1 by coefficients.
(3) The range that follows from min(s,d-s) <= 13, the eight pairs, and their duals (all these kernels are finite sums of monomials)
    with the two rules for the change of dimension only (no duality for integrated kernels)."""
import json, os, time
from lib6 import *
HERE = os.path.dirname(os.path.abspath(__file__)); B6 = os.path.join(HERE, '..', 'code_blind_A6')
src = open(os.path.join(B6, 'verify60.py')).read().split("if __name__=='__main__'")[0]
for a, b in (("hd=d//2;", "hd=Fr(d,2);"), ("({s},60) IS POSITIVE", "({s},{d}) IS POSITIVE"), ("a={j:(GX+GE+j*(hd-j),MC.constant(hd-2*j))", "a={j:(GX+GE+q_(j*(hd-j)),MC.constant(q_(hd-2*j)))")):
    assert src.count(a) == 1; src = src.replace(a, b)
print('(1) program of the second reader')
for f in forms3():
    if f['s'] not in (49, 61): continue
    g = dict(__file__=os.path.join(B6, 'verify60.py'), __name__='v'); exec(src, g); g['d'] = f['d']; load = json.load
    cert = dict(s=f['s'], d=f['d'], K=0, beta=[[0, u, v, str(b)] for (u, v), b in sorted(f['beta'].items())])
    class J:                                                # check() gets the converted certificate in place of a file
        load = staticmethod(lambda fh: cert)
    g['json'] = J; g['open'] = lambda *a: None; g['check'](f['s'])
print('(2) certificates of the second reader, own program')
for s in (17, 19, 21, 31, 33, 35, 37):
    t0 = time.time(); c = json.load(open(os.path.join(B6, 'cert_%d.json' % s))); d, K = c['d'], c['K']; H = (s+1)//2; assert (c['s'], d) == (s, 60)
    beta = {}
    for k, u, v, b in c['beta']:
        E = {(u, v): Fr(b)}
        for _ in range(k):                                  # times D/(PQ) = P/Q+Q/P+R^2/(PQ)-2-2R/Q-2R/P
            N = {}
            for (x, y), w in E.items():
                for (i, j), m in (((1, -1), 1), ((-1, 1), 1), ((-1, -1), 1), ((0, 0), -2), ((-1, 0), -2), ((0, -1), -2)): add(N, (x+i, y+j), m*w)
            E = N
        for (x, y), w in E.items():
            if x > y: add(beta, (x, y), w)
            elif x < y: add(beta, (y, x), -w)
    L = L_dict(beta, H); cB = vertex_constant(V(L), H); assert cB == 2*(s-1) and max(u+v for u, v in beta) < d//2+1 and structure_K2(L, H, K)
    ce = as_e(calP(beta, H, K, d)); sh = lambda l: [p(fmpq_poly([q(Xl(l, d)), 1])) for p in ce]
    l1 = next(l for l in range(2, 400) if all(min(p[i] for i in range(p.degree()+1)) >= 0 for p in sh(l)) and sh(l)[0][0] > 0); dep = 0
    for l in range(l1):
        r = positive(fmpq_poly([p(q(Xl(l, d))) for p in ce]), max(1, abs(Xl(l, d)))); assert r is not None, (s, l); dep = max(dep, r)
    print('   (%d,60): %d numbers beta, K=%d, c_B=%d, (K2) true; l<%d positive (depth %d), l>=%d: all coefficients >= 0  [%.1f s]' % (s, len(beta), K, cB, l1, dep, l1, time.time()-t0), flush=True)
print('(3) ranges')
base = [(49, 65)]+[(s, 60) for s in (17, 19, 21, 23, 25, 27, 31)]; base += [(d-s, d) for s, d in base]
ok = lambda s, d, m: min(s, d-s) <= m or any((s == a and d <= b) or (s <= a-1 and d-s <= b-a) for a, b in base)
for m in (13, 14):
    di = next(d for d in range(3, 300) if any(not ok(n, d, m) for n in range(2, d))); dr = next(d for d in range(3, 300) if any(not ok(Fr(k, 4), d, m) for k in range(5, 4*d)))
    print('   min(s,d-s)<=%d and the eight pairs with their duals: all integers for d <= %d, all real s for d <= %d' % (m, di-1, dr-1))
