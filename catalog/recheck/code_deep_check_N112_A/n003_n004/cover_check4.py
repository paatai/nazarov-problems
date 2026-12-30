# Curated by Paata Ivanisvili
"""
Exact check (rationals) that the certificate boxes for n = 4 cover all solutions that are not balls (PROOF_n3_n4.md, Section 2.4):
the union of the intervals [L1,L2] contains [1000/1412, .9954], every file has H >= min(L1^-3, 1.412 L2), and no file uses k-information.
Usage: python3 cover_check4.py cert.json ...       exit code 0 only if the cover is complete
"""
import sys, json
from fractions import Fraction as Fr
D = lambda v: Fr(repr(v)); lo, hi, rat = Fr(1000, 1412), Fr(9954, 10000), Fr(1412, 1000); B = []; ok = True
for fn in sys.argv[1:]:
    C = json.load(open(fn)); L1, L2, H = D(C['L1']), D(C['L2']), D(C['H']); o = C['opts']
    good = o['n'] == 4 and o['k2'] == 0 and H >= min(1 / L1 ** 3, rat * L2) and L1 < L2 < 1
    if not good: ok = False; print('BAD BOX', fn)
    B.append((L1, L2, fn.split('/')[-1], H))
B.sort(); x = lo
for L1, L2, nm, H in B:
    if L1 <= x: x = max(x, L2)
    else: ok = False; print('GAP', float(x), float(L1)); x = L2
ok = ok and x >= hi; print('n = 4: boxes', len(B), ':', 'COVER COMPLETE' if ok else 'COVER INCOMPLETE'); sys.exit(0 if ok else 1)
