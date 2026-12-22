# Curated by Paata Ivanisvili
# Writes the coefficients of Phi (see verify_Cd.cpp) with exact rational arithmetic, rounded outwards to doubles.
import json, sys, math
from fractions import Fraction as Fr
CD = {2: Fr('0.4327'), 3: Fr('0.6025'), 4: Fr('0.6954'), 5: Fr('0.7540'), 6: Fr('0.7950')}
def mul(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items(): k = tuple(i+j for i, j in zip(a, b)); r[k] = r.get(k, 0)+x*y
    return r
def add(p, q, c=1):
    r = dict(p)
    for k, y in q.items(): r[k] = r.get(k, 0)+c*y
    return r
def phi(d, L1, L2, C):                    # variables tau, eta, A, R  -> tau, eta, A, q
    one = {(0, 0, 0, 0): Fr(1)}; tau = {(1, 0, 0, 0): Fr(1)}; y = {(1, 0, 0, 0): Fr(1), (0, 1, 0, 1): Fr(1), (1, 0, 0, 1): Fr(-1)}; r = {(0, 0, 1, 1): Fr(-4), (0, 0, 1, 2): Fr(4)}; a = {(0, 0, 0, 0): Fr(1), (0, 0, 1, 1): Fr(-2)}
    f = add({(0, 0, 0, 0): C}, y, -1)
    for (i, j), c1 in L1.items():
        m = one
        for _ in range(i): m = mul(m, y)
        for _ in range(j): m = mul(m, r)
        f = add(f, mul(m, a), c1); f = add(f, mul(m, tau), L2[(i, j)])
    return {k: v*Fr(d, d+k[3]) for k, v in f.items() if v != 0}
def out(x):
    f = float(x); lo = f if Fr(f) <= x else math.nextafter(f, -math.inf); hi = f if Fr(f) >= x else math.nextafter(f, math.inf); return lo, hi
if __name__ == '__main__':
    T = json.load(open('fields.json'))
    for ds in sys.argv[1:]:                                  # '4' : C = C_4 ;  '4:0.72' : C = 0.72
        ds, C = ds.split(':') if ':' in ds else (ds, None); d = int(ds); name = ds if C is None else ds+'_'+C; C = CD[d] if C is None else Fr(C); L1 = {tuple(map(int, k.split(','))): Fr(v[0]) for k, v in T[ds].items()}; L2 = {tuple(map(int, k.split(','))): Fr(v[1]) for k, v in T[ds].items()}; p = phi(d, L1, L2, C)
        E = [4, 3, 4, 6]; assert all(k[i] < E[i] for k in p for i in range(4))
        with open('/tmp/cmw/phi_%s.txt' % name, 'w') as g:
            g.write('%d %d %d %d %d\n' % (d, *E))
            for i in range(E[0]):
                for j in range(E[1]):
                    for k in range(E[2]):
                        for l in range(E[3]): lo, hi = out(p.get((i, j, k, l), Fr(0))); g.write('%s %s\n' % (lo.hex(), hi.hex()))
        print(name, 'degrees+1', E, 'terms', len(p), 'sum of |coefficients| %.1f' % float(sum(abs(v) for v in p.values())))
