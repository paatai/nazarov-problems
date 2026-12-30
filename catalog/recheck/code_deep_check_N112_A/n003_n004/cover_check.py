# Curated by Paata Ivanisvili
"""
Exact check (rationals) that the certificate boxes for n = 3 cover all solutions that are not balls (PROOF_n3_n4.md, Section 1.4).
Domain:  L in [10/13, 997/1000],  0 < Hmax <= min(L^-2, 13/10 L),  k in [0,1]      (L = min rho, Hmax = max rho, k = marginal parameter of (F6)).
A certificate file covers   L in [L1,L2], Hmax <= H, and, if it uses k-information, only k in [k1,k2] and Hmax >= HH1 (no file of this folder does).
Usage: python3 cover_check.py cert.json ...        exit code 0 only if the cover is complete
"""
import sys, json
from fractions import Fraction as Fr
D = lambda v: Fr(repr(v)) if not isinstance(v, str) else Fr(v)
boxes = []
for fn in sys.argv[1:]:
    C = json.load(open(fn)); o = C['opts']
    b = dict(name=fn.split('/')[-1], L1=D(C['L1']), L2=D(C['L2']), H=D(C['H']), k1=Fr(0), k2=Fr(1), h=Fr(0))
    if o['k2'] > 0: b.update(k1=D(o['k1']), k2=D(o['k2']), h=D(o['HH1']))
    boxes.append(b)
lo, hi = Fr(10, 13), Fr(997, 1000); RAT = Fr(13, 10)
cuts = sorted({lo, hi} | {b[c] for b in boxes for c in ('L1', 'L2') if lo < b[c] < hi}); ok = True; used = set(); npieces = 0
for l0, l1 in zip(cuts[:-1], cuts[1:]):
    fam = [b for b in boxes if b['L1'] <= l0 and b['L2'] >= l1]
    Hm = min(1 / l0 ** 2, RAT * l1)                       # largest possible max rho on this L-piece
    hc = sorted({Fr(0), Hm} | {v for b in fam for v in (b['h'], b['H']) if 0 < v < Hm})
    for h0, h1 in zip(hc[:-1], hc[1:]):
        f2 = [b for b in fam if b['h'] <= h0 and b['H'] >= h1]
        kc = sorted({Fr(0), Fr(1)} | {v for b in f2 for v in (b['k1'], b['k2']) if 0 < v < 1})
        for k0, k1 in zip(kc[:-1], kc[1:]):
            f3 = [b['name'] for b in f2 if b['k1'] <= k0 and b['k2'] >= k1]; npieces += 1
            if not f3: ok = False; print('NOT COVERED: L in [%s,%s], Hmax in [%.5f,%.5f], k in [%s,%s]' % (l0, l1, h0, h1, k0, k1))
            else: used |= set(f3)
print('n = 3: boxes', len(boxes), ', needed', len(used), ', closed pieces checked', npieces, ':', 'COVER COMPLETE' if ok else 'COVER INCOMPLETE')
sys.exit(0 if ok else 1)
